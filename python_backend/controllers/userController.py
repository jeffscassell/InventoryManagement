from flask import request, jsonify
from http import HTTPStatus

from python_backend import database
from python_backend.labTypes import UserDict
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
                database.updateUserAdmin(id, state)
            case "freeze":
                database.updateUserFreeze(id, state)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return {}, HTTPStatus.OK


def register():
    """ Add a new user to the database. """
    
    userData: UserDict = request.get_json()

    if (not isinstance(userData, dict)):
            return {}, HTTPStatus.BAD_REQUEST
    
    try:
        database.addUser(userData)
    except EntryAlreadyExistsError:
        return makeMessage("Email is already registered"), HTTPStatus.CONFLICT
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return makeMessage("User registered successfully"), HTTPStatus.CREATED