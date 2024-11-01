from flask import Flask, jsonify, redirect, url_for, render_template, request, session, make_response, Response
from flask_cors import CORS
import jwt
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
from exceptions import DatabaseConnectionError



### SETUP ###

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

# configure specifics for CORS (cross origin resource sharing)
CORS(app, resources={
    r"/authenticate": {
        "origins": ["http://localhost:*"],
        "methods": ["GET", "POST", "PUT", "DELETE"],
        "allow_headers": ["Content-Type", "Authorization"],
        "expose_headers": ["Content-Type", "Authorization"],
        "supports_credentials": True
    }, r"/*": {  # all other routes
        "origins": ["http://localhost"],
        "methods": ["GET", "POST", "PUT", "DELETE"],
        "allow_headers": ["Content-Type"]
    },
})

# read JWT secrets from .env file
load_dotenv()  # read the stored file's variables into environment
ACCESS_TOKEN_SECRET = os.getenv("ACCESS_TOKEN_SECRET")  # read the variables from the environment
REFRESH_TOKEN_SECRET = os.getenv("REFRESH_TOKEN_SECRET")

if not ACCESS_TOKEN_SECRET or not REFRESH_TOKEN_SECRET:
    raise Exception("Problem retrieving JWT token secrets from environment variables")

database: MockDatabase = MockDatabase()
unallowedCharacters = ["/", ";"]



class UserDict(TypedDict):
    id: str
    firstName: str
    lastName: str
    phone: str
    isAdmin: bool
    isFrozen: bool

class JwtToken(TypedDict):
    user: UserDict
    exp: datetime.datetime
    iat: datetime.datetime
    sub: str
    
    

### ROUTES ###

# wrapper function for secure routes
# accepts a function that takes in any number/type of arguments, and returns any value
# this is also true for this function's return type
def authorizationRequired(adminRequired: bool = False) -> Callable:
    
    def tokenRequired(function: Callable[..., Any]) -> Callable[..., Any]:
        
        @wraps(function)
        def verifyToken(*args, **kwargs):
            token = None
            
            # check if access token is in header
            authorizationHeader = request.headers.get("Authorization")
            if (not authorizationHeader):
                return makeErrorResponse("Missing access token"), 401
            
            try:
                # extract token from header, in format "Bearer <token>"
                token = authorizationHeader.split(" ")[1]
                
                # verify token
                tokenData: JwtToken = jwt.decode(token, ACCESS_TOKEN_SECRET, algorithms=["HS256"])
            except jwt.ExpiredSignatureError:
                return makeErrorResponse("Access token has expired"), 401
            except jwt.InvalidTokenError:
                return makeErrorResponse("Invalid access token"), 403
            
            # check for admin privilege when required
            if (adminRequired):
                if (tokenData["user"]["isAdmin"] != True):
                    return makeErrorResponse("Admin privileges are required"), 403
            
            return function(tokenData, *args, **kwargs)
        
        return verifyToken
    
    return tokenRequired
      


@app.route("/authenticate", methods=["POST"])
def login():
    if not database.isConnected():
        return makeErrorResponse("Problem connecting to database"), 500

    if request.method == "POST":
        userFormData: dict = request.get_json()  # parse the data being sent from frontend into JSON
        userEmail = userFormData.get("email")
        userPassword = userFormData.get("password")
        
        # gatekeepers
        if not userEmail or not userPassword:
            return makeErrorResponse("Missing username or password"), 400
        # elif not inputIsSanitary(userEmail, 40):
        #     return {"error": f"Email max length is 40 characters, and the following characters are unallowed: {unallowedCharacters}"}, 400
        # elif not inputIsSanitary(userPassword, 20):
        #     return {"error": f"Password max length is 20 characters, and the following characters are unallowed: {unallowedCharacters}"}, 400
        #? what was the best practice way to check for username/password?
        elif not database.isValidLogin(userEmail, userPassword):
            return makeErrorResponse("Invalid login credentials"), 401
        
        # if we made it past the gatekeepers, do work
        try:
            user = database.readUserByEmail(userEmail)
        except:
            return makeErrorResponse("User not found in database"), 404
        
        # short-lived access token JWT, only valid for 15 minutes
        accessToken = jwt.encode({
            "user": {
                "id": user.id,
                "firstName": user.firstName,
                "lastName": user.lastName,
                "phone": user.phone,
                "isAdmin": user.isAdmin,
                "isFrozen": user.isFrozen
            },
            "exp": datetime.datetime.now() + datetime.timedelta(minutes=15),
            "iat": datetime.datetime.now(),
            "sub": "access"
        }, ACCESS_TOKEN_SECRET, algorithm="HS256")
        
        # long-lived refresh token JWT, good for 24 hours
        refreshToken = jwt.encode({
            "user": {
                "id": user.id,
                "firstName": user.firstName,
                "lastName": user.lastName,
                "phone": user.phone,
                "isAdmin": user.isAdmin,
                "isFrozen": user.isFrozen
            },
            "exp": datetime.datetime.now() + datetime.timedelta(days=1),
            "iat": datetime.datetime.now(),
            "sub": "refresh"
        }, REFRESH_TOKEN_SECRET, algorithm="HS256")
        
        # send access token in response body
        response = make_response(jsonify({
            "email": user.email,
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
    
    return makeErrorResponse("HTTP method is not supported on this endpoint"), 404


@app.route("/refresh", methods=["POST"])
def refresh():
    # get refresh token from cookie
    refreshToken = request.cookies.get("refreshToken")
    
    if not refreshToken:
        return makeErrorResponse("Refresh token is missing"), 401
    
    try:
        # verify token. will raise an exception if invalid
        tokenData: JwtToken = jwt.decode(refreshToken, REFRESH_TOKEN_SECRET, algorithms=["HS256"])
        
        newAccessToken = jwt.encode({
            "user": {
                "id": tokenData["user"]["id"],
                "firstName": tokenData["user"]["firstName"],
                "lastName": tokenData["user"]["lastName"],
                "phone": tokenData["user"]["phone"],
                "isAdmin": tokenData["user"]["isAdmin"],
                "isFrozen": tokenData["user"]["isFrozen"]
            },
            "exp": datetime.datetime.now() + datetime.timedelta(minutes=15),
            "iat": datetime.datetime.now(),
            "sub": "access"
        }, ACCESS_TOKEN_SECRET, algorithm="HS256")
        
        return jsonify({"accessToken": newAccessToken})
    
    except jwt.ExpiredSignatureError:
        return makeErrorResponse("error": "Refresh token has expired"), 401
    except jwt.InvalidTokenError:
        return makeErrorResponse("Invalid refresh token"), 401
    

@app.route("/register", methods=["POST"])
def register():
    return {}


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


@app.route("/books", methods=["GET", "POST"])
def books():
    # convert JSON to InventoryItemAttributes

    # validate

    # if validation errors, return to page and populate page's fields, report errors

    # if no errors, create inventory item in database

    # return to same page, empty the fields, report success

    ...


@app.route("/add/device", methods=["GET", "POST"])
def addDevice():
    ...


@app.route("/add/equipment", methods=["GET", "POST"])
def addEquipment():
    ...


@app.route("/add/io_cable", methods=["GET", "POST"])
def addIO_Cable():
    ...


# search through the entire inventory
@app.route("/inventory")
def inventory():
    
    # don't forget to disable caching
    pass


# view a specific item in the inventory
@app.route("/item/<inventorySerial>")
def viewItem(inventorySerial):
    return inventorySerial

@app.route("/admin")
def admin():
    if "user" not in session: 
        return render_template("login.html")
    
    user: User = session["user"]
    if not user.isAdmin:
        return redirect("/")

    adminSubPage = request.args.get("adminSubPage", default="checkInInventory")
    # use different buttons for showing all users, all inventory, etc.
    # records will be the only thing that an admin can't delete

    response = make_response(render_template("admin.html", adminSubPage=adminSubPage))
    disableCaching(response)
    return response



##### FUNCTIONS #####

def databaseIsConnected() -> bool:
    if database.isConnected():
        return True

    session["notification"] = "No database connection"
    return False

def makeErrorResponse(error: str) -> Response:
    return jsonify({"error": error})

def inputIsSanitary(input: str, maxLength: int):
    """
    Checks the passed string for adherence to whatever limitations we impose (6 characters
    in the username, etc.)
    """

    if len(input) > maxLength:
        return False
    for character in unallowedCharacters:
        if character in input:
            return False
        
    return True

def disableCaching(response: Response):
    """
    Prevents the caching of a response to a client (meaning the end user's page won't cache, which
    should be used on sensitive areas of the application that require authentication).
    """

    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"  # HTTP 1.1
    response.headers["Pragma"] = "no-cache"  # HTTP 1.0
    response.headers["Expires"] = "0"  # proxies



if __name__ == "__main__":
    app.run(debug=True)


class UnsanitaryInputError(Exception):
    pass