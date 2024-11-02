from flask import Flask, jsonify, redirect, request, make_response, Response
from flask_cors import CORS
import jwt
import bcrypt
import base64
import datetime
from typing import Callable, Any, TypedDict
from functools import wraps
import os
from dotenv import load_dotenv

#from database.database_mysql import MySqlDatabase
from databaseMock import MockDatabase
from attributeValidator import AttributeValidator
from user import User
from record import Record
from exceptions import DatabaseConnectionError, InvalidLoginError, EmailAlreadyExistsError



#======
# SETUP
#======


# if the folder names don't match these defaults, they must be specified here
# template_folder = templates -- HTML pages to be processed and then served to users
# static_folder = static -- static objects like pictures, CSS sheets
app = Flask("LabInventory", static_folder="staticFiles")

# flask_session
# performs server-side session management (Flask's built-in session management goes into client side)
# ref: https://flask-session.readthedocs.io/en/latest/
SESSION_TYPE = "filesystem"  # slow because it stores on disk rather than memory, but no setup/server
PERMANENT_SESSION_LIFETIME = 1800  # sessions last 30 minutes, or 1,800 seconds
app.config.from_object(__name__)  # reads the above variables into the app's config directly from this file

#! current configuration isn't specific and allows all methods and authorization on all routes
# configure specifics for CORS (cross origin resource sharing)
CORS(app, resources={
    r"/*": {  # all routes
        "origins": ["http://localhost:*"],
        "methods": ["GET", "POST", "PUT", "DELETE"],
        "allow_headers": ["Content-Type", "Authorization"],
        "expose_headers": ["Content-Type", "Authorization", "Set-Cookie"],
        "supports_credentials": True
    }
    # r"/authenticate": {  # specific route
    #     "origins": ["http://localhost"],
    #     "methods": ["GET", "POST", "PUT", "DELETE"],
    #     "allow_headers": ["Content-Type"]
    # },
})

# read JWT secrets from .env file
load_dotenv()  # read the stored file's variables into environment
ACCESS_TOKEN_SECRET = os.getenv("ACCESS_TOKEN_SECRET")  # read the variables from the environment
REFRESH_TOKEN_SECRET = os.getenv("REFRESH_TOKEN_SECRET")

if not ACCESS_TOKEN_SECRET or not REFRESH_TOKEN_SECRET:
    raise Exception("Problem retrieving JWT secrets from environment variables")

database: MockDatabase = MockDatabase()



class UserDict(TypedDict):
    id: str
    firstName: str
    lastName: str
    email: str
    phone: str
    isAdmin: bool
    isFrozen: bool

class JwtToken(TypedDict):
    user: UserDict
    exp: datetime.datetime
    iat: datetime.datetime
    sub: str


#=======
# ROUTES
#=======


@app.route("/authenticate", methods=["POST"])
def login():

    userFormData: dict = request.get_json()  # parse the data being sent from frontend into JSON
    userEmail = userFormData.get("email")
    userPassword = userFormData.get("password")
    
    # gatekeepers
    if (not userEmail or not userPassword):  # missing email or password
        return makeMessage("Missing username or password"), 400
    
    # todo input validation
    
    try:
        database.isValidLogin(userEmail, userPassword)
    except InvalidLoginError:
        return makeMessage("Invalid login credentials"), 401
    except DatabaseConnectionError:
        returnDatabaseConnectionError()

    
    # if we made it past the gatekeepers, do work
    try:
        user: User = database.readUserByEmail(userEmail)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    # short-lived access token JWT, only valid for 15 minutes
    accessToken = makeAccessToken(user)
    
    # long-lived refresh token JWT, good for 24 hours
    refreshToken = makeRefreshToken(user)
    
    # send access token in response body
    response = make_response(jsonify({
        "accessToken": accessToken
    }))
    
    # send refresh token in an HTTP-only cookie (Javascript cannot access it)
    response.set_cookie(
        "refreshToken", refreshToken,
        max_age=24 * 60 * 60,  # valid for 24 hours
        httponly=True,  # prevent JS access to cookie
        # secure=True,  # for HTTPS connections
        samesite="Lax"  # CSRF protection
    )
    
    return response


@app.route("/refresh", methods=["GET"])
def refreshAccessToken():
    """
    When a client's access token has expired it requests a new one from this function.
    The client will send their refresh token, which lives in a HTTP-only cookie, to create
    the new access token.
    """
    
    # get refresh token from cookie
    refreshToken = request.cookies.get("refreshToken")
    
    if not refreshToken:
        return makeMessage("Refresh token is missing"), 401
    
    try:
        # verify refresh token
        tokenData: JwtToken = jwt.decode(refreshToken, REFRESH_TOKEN_SECRET, algorithms=["HS256"])
        
        # extract user data from refresh token to create new access token
        userData: UserDict = tokenData.get("user")
        user: User = User(**userData)
        
        newAccessToken = makeAccessToken(user)
        
        return jsonify({"accessToken": newAccessToken})
    
    except jwt.ExpiredSignatureError:
        return makeMessage("Refresh token has expired"), 403
    except jwt.InvalidTokenError:
        return makeMessage("Invalid refresh token"), 401


@app.route("/logout", methods=["POST"])
def logout():
    
    response = make_response(makeMessage("Logged out successfully"))
    
    # clear the client's refresh token cookie
    # response.set_cookie("refreshToken", "", expires=0)
    response.delete_cookie("refreshToken", "/", "localhost")
    
    return response
    

@app.route("/register", methods=["POST"])
def register():
    formData: dict = request.get_json()
    
    email = formData.get("email")
    firstName = formData.get("firstName")
    lastName = formData.get("lastName")
    phone = formData.get("phone", "")  # use an empty string if blank, for typing
    password: str = formData.get("password", "")
    
    if (not email or not firstName or not lastName or not password):
        return makeMessage("Email, first and last name, and password are required fields"), 400
    
    # TODO validate inputs
    
    # check for duplicate in database
    try:
        database.checkNewEmailExists(email)
    except EmailAlreadyExistsError:
        return makeMessage("Email is already registered"), 409
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
        
    hashedPassword = hashPassword(password)
    
    try:
        database.createUser(
            email = email,
            firstName = firstName,
            lastName = lastName,
            hashedPassword = hashedPassword,
            phone = phone
        )
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return makeMessage("User registered successfully"), 201


@app.route("/books", methods=["GET", "POST"])
def books():
    # convert JSON to InventoryItemAttributes

    # validate

    # if validation errors, return to page and populate page's fields, report errors

    # if no errors, create inventory item in database

    # return to same page, empty the fields, report success

    return {}


@app.route("/add/device", methods=["GET", "POST"])
def addDevice():
    return {}


@app.route("/add/equipment", methods=["GET", "POST"])
def addEquipment():
    return {}


@app.route("/add/io_cable", methods=["GET", "POST"])
def addIO_Cable():
    return {}


# return inventory groups
@app.route("/inventory")
def inventory():
    
    return {}


# retrieve a specific item from inventory
@app.route("/item/<inventorySerial>")
def viewItem(inventorySerial):
    return inventorySerial


#==========
# FUNCTIONS
#==========


def hashPassword(password: str) -> str:
    passwordBytes = password.encode()  # convert password string to bytes
    hashedPasswordBytes = bcrypt.hashpw(passwordBytes, bcrypt.gensalt())  # hash and salt the bytes
    
    # convert raw hashed bytes (e.g., 0xFE) into base64 encoded bytes (still 0x0e, or similiar). this is crucial,
    # because the bytes have now been grouped in such a way that they can be represented as ASCII (e.g., aeT79p==).
    # this is necessary because raw bytes (0xFF) could potentially be a non-printable character that cannot convert into a string
    # (e.g., linefeed, carriage return, etc.)
    base64HashedPasswordBytes = base64.b64encode(hashedPasswordBytes)
    base64HashedPasswordString = base64HashedPasswordBytes.decode()  # convert bytes back into string
    return base64HashedPasswordString


def passwordsMatch(password: str, hashedPassword: str) -> bool:
    return bcrypt.checkpw(password.encode(), base64.b64decode(hashedPassword.encode()))


# accepts a function that takes in any number/type of arguments, and returns any value
# this is also true for this function's return type
def tokenRequired(function: Callable[..., Any]) -> Callable[..., Any]:
    """ Decorator function for routes requiring authentication. """
    
    @wraps(function)
    def verifyToken(*args, **kwargs):
        token = None
        
        # check if access token is in header
        authorizationHeader = request.headers.get("Authorization")
        if (not authorizationHeader):
            return makeMessage("Missing access token"), 401
        
        try:
            # extract token from header, in format "Bearer <token>"
            token = authorizationHeader.split(" ")[1]
            
            # verify token
            tokenData: JwtToken = jwt.decode(token, ACCESS_TOKEN_SECRET, algorithms=["HS256"])
        except jwt.ExpiredSignatureError:
            return makeMessage("Access token has expired"), 403
        except jwt.InvalidTokenError:
            return makeMessage("Invalid access token"), 401
        
        # check for admin privilege when required
        # if (adminRequired):
        #     if (tokenData["user"]["isAdmin"] != True):
        #         return makeErrorMessage("Admin privileges are required"), 403
        
        return function(tokenData, *args, **kwargs)
    
    return verifyToken


def returnDatabaseConnectionError() -> tuple[Response, int]:
    return makeMessage("Problem connecting to database"), 500


def makeMessage(message: str) -> Response:
    """ Creates a JSON with a "message" key, with the passed argument as its value. For use as a Response object. """
    return jsonify({"message": message})


def makeAccessToken(user: User) -> str:
    return jwt.encode({
        "user": {
            "id": user.id,
            "firstName": user.firstName,
            "lastName": user.lastName,
            "email": user.email,
            "phone": user.phone,
            "isAdmin": user.isAdmin,
            "isFrozen": user.isFrozen
        },
        "exp": datetime.datetime.now() + datetime.timedelta(minutes=15),
        "iat": datetime.datetime.now(),
        "sub": "access"
    }, ACCESS_TOKEN_SECRET, algorithm="HS256")
    
    
def makeRefreshToken(user: User) -> str:
    return jwt.encode({
        "user": {
            "id": user.id,
            "firstName": user.firstName,
            "lastName": user.lastName,
            "email": user.email,
            "phone": user.phone,
            "isAdmin": user.isAdmin,
            "isFrozen": user.isFrozen
        },
        "exp": datetime.datetime.now() + datetime.timedelta(days=1),
        "iat": datetime.datetime.now(),
        "sub": "refresh"
    }, REFRESH_TOKEN_SECRET, algorithm="HS256")



if __name__ == "__main__":
    app.run(debug=True)



class UnsanitaryInputError(Exception): ...