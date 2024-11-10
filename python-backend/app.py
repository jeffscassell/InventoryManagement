from flask import Flask, jsonify, redirect, request, make_response, Response
from flask_cors import CORS
import jwt
import bcrypt
import base64
import datetime
from typing import Callable, Any, TypedDict, Concatenate
from functools import wraps
from os import getenv
from dotenv import load_dotenv
from http import HTTPStatus

#from database.database_mysql import MySqlDatabase
from databaseMock import MockDatabase
from attributeValidator import AttributeValidator
from user import User
from record import Record
from exceptions import DatabaseConnectionError, InvalidLoginError, EntryAlreadyExistsError
from labTypes import ItemTypes, AddressTypes



#======
# SETUP
#======


# if the folder names don't match these defaults, they must be specified here
# template_folder = templates -- HTML pages to be processed and then served to users
# static_folder = static -- static objects like pictures, CSS sheets
app = Flask("LabInventory", static_folder="staticFiles")

#! current configuration isn't specific and allows all methods and authorization on all routes
# configure specifics for CORS (cross origin resource sharing)
CORS(app, resources={
    r"/*": {  # all routes
        "origins": ["http://localhost:*"],
        "methods": ["GET", "POST", "PATCH", "DELETE"],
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
ACCESS_TOKEN_SECRET = getenv("ACCESS_TOKEN_SECRET")  # read the variables from the environment
REFRESH_TOKEN_SECRET = getenv("REFRESH_TOKEN_SECRET")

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

#===============
# Misc functions
#===============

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


def returnDatabaseConnectionError() -> tuple[Response, int]:
    return makeMessage("Problem connecting to database"), HTTPStatus.INTERNAL_SERVER_ERROR


def makeMessage(message: str) -> Response:
    """
    Creates a JSON with a "message" key, with the passed argument as its value. For use as a Response object.
    Can be used in conjuction with HTTP status codes, such as:
    return makeMessage("Success"), 200
    
    :return Response: jsonify({"message": message})
    """
    return jsonify({"message": message})


def makeAccessToken(user: User) -> str:
    """
    Creates a short-lived (15 minute) JSON Web Token (JWT) for use by clients.
    Uses the HS256 algorithm, and a 64-byte secret read from a local `.env` file.
    
    :param user: Accepts a User object to create the client's credentials within
    the token.
    
    :return str: The returned access token is a long string.
    """
    
    if (not ACCESS_TOKEN_SECRET):
        raise Exception("Missing access token secret")
    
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
        "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=15),
        "iat": datetime.datetime.now(),
        "sub": "access"
    }, ACCESS_TOKEN_SECRET, algorithm="HS256")
    
    
def makeRefreshToken(user: User) -> str:
    """
    Creates a long-lived (24 hours) JSON Web Token (JWT) for use by clients, and lives as
    an HTTP-only cookie in the browser, unavailable to javascript. Uses the HS256
    algorithm, and a 64-byte secret read from a local `.env` file.
    
    :param user: Accepts a User object to create the client's credentials within
    the token.
    
    :return str: The returned access token is a long string.
    """
    
    if (not REFRESH_TOKEN_SECRET):
        raise Exception("Missing refresh token secret")
    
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
        "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=1),
        "iat": datetime.datetime.now(),
        "sub": "refresh"
    }, REFRESH_TOKEN_SECRET, algorithm="HS256")


# decorator for routes that require authentication
def tokenRequired(function: Callable[Concatenate[User, ...], Any]) -> Callable:
    """
    Decorator function for routes requiring authentication. Passes the user's information
    into the route's function
    
    .. ATTENTION::
        Any routes using this decorator **require** a `user` parameter within the function's signature.
        
        `@tokenRequired`
        
        `def routeFunction(user: User): ...`
    
    """
    
    @wraps(function)
    def verifyToken(*args, **kwargs):
        token = None
        
        if (not ACCESS_TOKEN_SECRET):
            raise Exception("Missing access token secret")
        
        # check if access token is in header
        authorizationHeader = request.headers.get("Authorization")
        if (not authorizationHeader):
            return makeMessage("Missing access token"), HTTPStatus.UNAUTHORIZED
        
        try:
            # extract token from header, in format "Bearer <token>"
            token = authorizationHeader.split(" ")[1]
            
            # verify token
            tokenData: JwtToken = jwt.decode(token, ACCESS_TOKEN_SECRET, algorithms=["HS256"])
            
            userData = tokenData.get("user")
            user: User = User(**userData)
            
        except jwt.ExpiredSignatureError:
            return makeMessage("Access token has expired"), HTTPStatus.FORBIDDEN
        except jwt.InvalidTokenError:
            return makeMessage("Invalid access token"), HTTPStatus.UNAUTHORIZED
        
        return function(user=user, *args, **kwargs)
    
    return verifyToken

#======================
# Authentication routes
#======================

@app.route("/authenticate", methods=["POST"])
def login():
    userFormData = request.get_json()  # parse the data being sent from frontend into JSON

    if (not isinstance(userFormData, dict)):
        return {}, HTTPStatus.BAD_REQUEST

    userEmail = userFormData.get("email")
    userPassword = userFormData.get("password")
    
    # gatekeepers
    if (not userEmail or not userPassword):  # missing email or password
        return makeMessage("Missing username or password"), HTTPStatus.BAD_REQUEST
    
    # todo input validation
    
    # todo replace with ORM
    try:
        database.isValidLogin(userEmail, userPassword)
    except InvalidLoginError:
        return makeMessage("Invalid login credentials"), HTTPStatus.UNAUTHORIZED
    except DatabaseConnectionError:
        returnDatabaseConnectionError()

    
    # if we made it past the gatekeepers, do work
    # todo replace with ORM
    try:
        user = database.readUserByEmail(userEmail)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    if (user == None):
        return makeMessage("User not found"), HTTPStatus.NOT_FOUND
    
    user = User(**user)
    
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
    
    return response, HTTPStatus.OK


@app.route("/refresh", methods=["GET"])
def refreshAccessToken():
    """
    When a client's access token has expired it requests a new one from this function.
    The client will send their refresh token, which lives in an HTTP-only cookie, to create
    the new access token. If the refresh token has expired user must authenticate again.
    """
    
    # get refresh token from cookie
    refreshToken = request.cookies.get("refreshToken")

    if (not REFRESH_TOKEN_SECRET):
        raise Exception("Missing refresh token secret")
    
    if not refreshToken:
        return makeMessage("Refresh token is missing"), HTTPStatus.UNAUTHORIZED
    
    try:
        # verify refresh token
        tokenData: JwtToken = jwt.decode(refreshToken, REFRESH_TOKEN_SECRET, algorithms=["HS256"])
        
        # extract user data from refresh token to create new access token
        userData: UserDict = tokenData.get("user")
        user: User = User(**userData)
        
        newAccessToken = makeAccessToken(user)
        
        return jsonify({"accessToken": newAccessToken}), HTTPStatus.OK
    
    except jwt.ExpiredSignatureError:
        return makeMessage("Refresh token has expired, re-login"), HTTPStatus.FORBIDDEN
    except jwt.InvalidTokenError:
        return makeMessage("Invalid refresh token"), HTTPStatus.UNAUTHORIZED


@app.route("/logout", methods=["POST"])
def logout():
    response = make_response(makeMessage("Logged out successfully"))
    
    # clear the client's refresh token cookie
    response.set_cookie("refreshToken", "", expires=0)
    
    # alternate way to delete cookie, but requires specifics that might change after development (localhost)
    # response.delete_cookie("refreshToken", "/", "localhost")
    
    return response, HTTPStatus.OK
    
#============
# User routes
#============

@app.route("/register", methods=["POST"])
def register():
    """ Add a new user to the database. """
    
    formData = request.get_json()

    if (not isinstance(formData, dict)):
            return {}, HTTPStatus.BAD_REQUEST
    
    email = formData.get("email")
    firstName = formData.get("firstName")
    lastName = formData.get("lastName")
    phone: str = formData.get("phone", "")  # use an empty string if blank, for typing
    password: str = formData.get("password", "")
    
    if (not email or not firstName or not lastName or not password):
        return makeMessage("Email, first and last name, and password are required fields"), HTTPStatus.BAD_REQUEST
    
    # TODO validate inputs
    
    # TODO standardize inputs (like phone number)
    
    hashedPassword = hashPassword(password)
    
    # todo replace with ORM
    try:
        database.createUser(
            email = email,
            firstName = firstName,
            lastName = lastName,
            hashedPassword = hashedPassword,
            phone = phone
        )
    except EntryAlreadyExistsError:
        return makeMessage("Email is already registered"), HTTPStatus.CONFLICT
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return makeMessage("User registered successfully"), HTTPStatus.CREATED


@app.route("/users", defaults={"id": None}, methods=["GET"])
@app.route("/users/<int:id>", methods=["GET", "PATCH", "DELETE"])
@tokenRequired
def handleUsers(user: User, id: int):
    # admin required for everything
    if (not user.isAdmin):
        return makeMessage("Admin privilege required"), HTTPStatus.FORBIDDEN
    
    # get all users
    if (id == None and request.method == "GET"):
        users = []
        try:
            users = database.readAllUsers()
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
            
        return jsonify(users)
    
    # get single user
    if (id != None and request.method == "GET"):
        try:
            fetchedUser = database.readUserById(id)
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
        
        if (fetchedUser == None):
            return {}, HTTPStatus.NOT_FOUND
        
        return jsonify(fetchedUser)
    
    # update a user (freeze/unfreeze or grant/remove admin)
    if (id != None and request.method == "PATCH"):
        actionData = request.get_json()

        if (not isinstance(actionData, dict)):
            return {}, HTTPStatus.BAD_REQUEST
        
        property = actionData.get("property")  # admin or freeze
        state = actionData.get("state", False)  # true or false, enable or disable

        try:
            state = bool(state)
        except:
            return {}, HTTPStatus.BAD_REQUEST
        
        if (property not in ["admin", "freeze"]):
            return {}, HTTPStatus.BAD_REQUEST
        
        # todo update with ORM
        try:
            match property:
                case "admin":
                    database.modifyUserAdmin(id, state)
                case "freeze":
                    database.modifyUserFreeze(id, state)
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
        
        return {}, HTTPStatus.OK
                    
    
    # todo soft delete a user
    
    return {}, HTTPStatus.NOT_FOUND

#=================
# Inventory routes
#=================

@app.route("/allItems/<string:type>", defaults={"id": None}, methods=["POST"])  # add a new item group (e.g., 4 new instances of "C Programming" book)
@app.route("/allItems/<string:type>/<int:id>", methods=["GET", "PATCH", "DELETE"])  # fetch, update, or delete an item group
@tokenRequired
def handleInventoryItem(user: User, type: str, id: int):
    """
    Handle all instances ("item group") of a single inventory item (need type, optional id for a specific item).
    i.e., retrieve information on all copies of the "Linux Basics for Hackers" book.
    """
    
    if (not type in ItemTypes):
        return makeMessage("Invalid item type"), HTTPStatus.BAD_REQUEST
    
    
    # add new item
    if (id == None and request.method == "POST"):
        if (not user.isAdmin):
            return makeMessage("Admin privilege required"), HTTPStatus.FORBIDDEN
    
        itemData: dict = request.get_json()
        quantityStr: str = itemData.get("quantity", "")
        quantityInt: int  # to make typing happy about quantity being a str, convert to int ahead
        
        if (not quantityStr):
            return makeMessage("Quantity required"), HTTPStatus.BAD_REQUEST
        elif (quantityStr.isdecimal()):  # good path, continue forward
            quantityInt = int(quantityStr)
        else:
            return makeMessage("Quantity must be a positive number"), HTTPStatus.BAD_REQUEST
        
        errors = {}
        
        # todo probably remove after ORM implementation
        match type:
            case ItemTypes.BOOK:
                errors = AttributeValidator.validateBook(itemData)
            case ItemTypes.DEVICE:
                errors = AttributeValidator.validateDevice(itemData)
            case ItemTypes.EQUIPMENT:
                errors = AttributeValidator.validateEquipment(itemData)
            case ItemTypes.CABLE:
                errors = AttributeValidator.validateIO_Cable(itemData)
    
        if (len(errors) > 0):
            return jsonify({"errors": errors}), HTTPStatus.BAD_REQUEST
        
        # todo add items via ORM instead of raw SQL.. it's just gonna save a lot of time
        # todo return the serial numbers for every item added
        for _ in range(quantityInt):
            break
        
        # todo remove after development
        serials = []
        for x in range(quantityInt):
            serials.append(f"ICF-0000{x}")
        
        return jsonify(serials), HTTPStatus.CREATED
    
    
    # get all items of item id
    if (id != None and request.method == "GET"):
        items: list[dict[str, Any]] = []
        
        # todo update with ORM
        try:
            items = database.readAllItemsById(type, id)
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
            
        return jsonify(items)
    
    
    # update all items of item id
    if (id != None and request.method == "PATCH"):
        if (not user.isAdmin):
            return HTTPStatus.FORBIDDEN
        
        # todo implement updates to all items of a matching id
    
    # soft delete all items of item id
    if (id != None and request.method == "DELETE"):
        if (not user.isAdmin):
            return HTTPStatus.FORBIDDEN
        
        # todo implement soft delete of all items of a matching id
    
    
    return makeMessage("Not found"), HTTPStatus.NOT_FOUND


@app.route("/singleItem/<string:inventorySerial>", methods=["GET", "PATCH", "DELETE"])
@tokenRequired
def viewItem(user: User, inventorySerial: str):
    """
    Access a singular, specific item from inventory. Returns the item details as well as its type.
    e.g., fetch the single "Linux Basics for Hackers" book with the specified inventory serial.
    """
    
    # todo implement fetching an item
    # no admin required
    if (inventorySerial and request.method == "GET"):
        itemType = database.readItemTypeBySerial(inventorySerial)
        item = database.readItem(itemType, inventorySerial)
        
        return {"itemType": itemType, "item": item}
    
    # todo implement updating an item
    # admin required
    
    # todo implement soft deleting an item
    # admin required
    
    return {}, HTTPStatus.NOT_FOUND


@app.route("/inventory", methods=["GET"])
@tokenRequired
def inventory(user: User):
    """
    Return all inventory item groups of all item types. e.g., 4 "Linux Basics for Hackers" books and
    2 "C Programming" books, 3 "Ring Doorbell" devices, etc.).
    An expensive call to make to the database.
    """
    
    # TODO implement caching (use a global to track when any of the items change to clear cache, or modify cache directly with change)
    
    # todo update fetches with ORM
    # fetch all book groups
    bookGroups = None
    try:
        bookGroups = database.readAllItemGroupsByType(ItemTypes.BOOK)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
        
    # fetch all device groups
    deviceGroups = None
    try:
        deviceGroups = database.readAllItemGroupsByType(ItemTypes.DEVICE)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    # fetch all equipment groups
    equipmentGroups = None
    try:
        equipmentGroups = database.readAllItemGroupsByType(ItemTypes.EQUIPMENT)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
        
    # fetch all cable groups
    cableGroups = None
    try:
        cableGroups = database.readAllItemGroupsByType(ItemTypes.CABLE)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    
    itemGroups = {"itemGroups": {
        "books": bookGroups,
        "devices": deviceGroups,
        "equipment": equipmentGroups,
        "cables": cableGroups
    }}
    
    return jsonify(itemGroups)

#==================================
# Records/check-in/check-out routes
#==================================

@app.route("/checkIn/<string:serial>", methods=["POST"])
@tokenRequired
def checkInItem(user: User, serial: str):
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    if (serial):
        # todo implement with ORM
        # mark item as available
        # close record
        return {}, HTTPStatus.OK


@app.route("/checkOut/<string:serial>", methods=["POST"])
@tokenRequired
def checkOutItem(user: User, serial: str):
    # todo implement with ORM
    if (serial):
        return {}, HTTPStatus.OK
    
    return {}, HTTPStatus.NOT_FOUND


@app.route("/records/all", defaults={"id": None}, methods=["GET"])
@app.route("/records/user/<int:id>", methods=["GET"])
@tokenRequired
def getUserRecords(user: User, id: int):
    """
    Fetch a user's open *and closed* records.
    """
    
    # get all records, open and closed, from current user
    if (id == None):
        records = []
        
        # todo update with ORM
        try:
            records = database.readAllRecordsOfUser(user.id)
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
        
        return jsonify(records)
    
    
    # get all records, open and closed, from a specific user
    if (id != None):
        if (not user.isAdmin):
            return {}, HTTPStatus.FORBIDDEN
        
        try:
            records = database.readAllRecordsOfUser(id)
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
        
        return jsonify(records)
    
    return {}, HTTPStatus.NOT_FOUND


@app.route("/records/overdue", methods=["GET"])
@tokenRequired
def getOverdueRecords(user: User):
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    # todo fetch all overdue records using ORM


@app.route("/records", defaults={"id": None}, methods=["GET"])
@app.route("/records/<int:id>", methods=["GET", "PATCH", "DELETE"])
@tokenRequired
def handleRecords(user: User, id: int):
    """
    Fetch current user's open records, or any user's specific single record.
    """
    
    # get open records for current user
    if (id == None and request.method == "GET"):
        records = []
        
        # todo update with ORM
        try:
            records = database.readOpenRecordsOfUser(user.id)
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
            
        return jsonify(records)
    
    
    # get specific record matching id
    if (id != None and request.method == "GET"):
        record = {}
        
        # todo update with ORM
        try:
            record = database.readRecord(id)
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
        
        # if current user is not the owner of the record, and is not an admin
        if (record.get("userId") != user.id):
            if (not user.isAdmin):
                return {}, HTTPStatus.FORBIDDEN

        return jsonify(record)
        
    return {}, HTTPStatus.NOT_FOUND

#===============================
# Routes for misc. list fetching
#===============================

@app.route("/manufacturers", methods=["GET"])
@tokenRequired
def getManufacturers(user: User):
    """ Fetch list of manufacturers. """
    
    manufacturers = []

    # todo update with ORM
    try:
        manufacturers = database.readManufacturers()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(manufacturers)


@app.route("/features", methods=["GET"])
@tokenRequired
def getFeatures(user: User):
    """ Fetch list of features. """
    
    features = []

    # todo update with ORM
    try:
        features = database.readFeatures()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(features)


@app.route("/addressTypes", methods=["GET"])
@tokenRequired
def getAddressTypes(user: User):
    """ Fetch list of address types (IPv4, MAC, etc.). """
    
    addressTypes = []

    # todo update with ORM
    try:
        addressTypes = database.readAddressTypes()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(addressTypes)


@app.route("/equipmentTypes", methods=["GET"])
@tokenRequired
def getEquipmentTypes(user: User):
    """ Fetch list of equipment types. """
    
    equipmentTypes = []

    # todo update with ORM
    try:
        equipmentTypes = database.readEquipmentTypes()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(equipmentTypes)


@app.route("/deviceTypes", methods=["GET"])
@tokenRequired
def getDeviceTypes(user: User):
    """ Fetch list of device types. """
    
    deviceTypes = []

    # todo update with ORM
    try:
        deviceTypes = database.readDeviceTypes()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(deviceTypes)


@app.route("/authors", methods=["GET"])
@tokenRequired
def getAuthors(user: User):
    """ Fetch authors list. """
    
    authors = []
    
    # todo update with ORM
    try:
        authors = database.readAuthors()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
        
    return jsonify(authors)



if __name__ == "__main__":
    app.run(debug=True)