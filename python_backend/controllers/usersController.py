from flask import request, jsonify
from http import HTTPStatus

from python_backend import database
from python_backend.types import UserDict
from python_backend.exceptions import DatabaseConnectionError, EntryAlreadyExistsError
from python_backend.apiFunctions import returnDatabaseConnectionError, makeMessage, hashPassword



def getAllUsers():
    users = []
    try:
        users = database.readAllUsers()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
        
    return jsonify(users)


def getSingleUser(id: int):
    try:
        fetchedUser = database.readUserById(id)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    if (fetchedUser == None):
        return {}, HTTPStatus.NOT_FOUND
    
    return jsonify(fetchedUser)


def updateUser(id: int):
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


def register():
    """ Add a new user to the database. """
    
    userData: UserDict = request.get_json()

    if (not isinstance(userData, dict)):
            return {}, HTTPStatus.BAD_REQUEST
    
    # todo move to database implementation
    # email = formData.get("email")
    # firstName = formData.get("firstName")
    # lastName = formData.get("lastName")
    # phone: str = formData.get("phone", "")  # use an empty string if blank, for typing
    # password: str = formData.get("password", "")
    
    # if (not email or not firstName or not lastName or not password):
    #     return makeMessage("Email, first and last name, and password are required fields"), HTTPStatus.BAD_REQUEST
    
    # TODO validate inputs
    
    # TODO standardize inputs (like phone number)
    
    # hashedPassword = hashPassword(password)
    
    # todo replace with ORM
    try:
        database.createUser(userData)
    except EntryAlreadyExistsError:
        return makeMessage("Email is already registered"), HTTPStatus.CONFLICT
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return makeMessage("User registered successfully"), HTTPStatus.CREATED