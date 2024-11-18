from flask import request, make_response, Response, jsonify
from http import HTTPStatus
import jwt

from python_backend import database, REFRESH_TOKEN_SECRET, ACCESS_TOKEN_SECRET
from python_backend.apiFunctions import makeMessage, returnDatabaseConnectionError, makeAccessToken, makeRefreshToken
from python_backend.exceptions import DatabaseConnectionError, InvalidCredentialsError, EntryAlreadyExistsError
from python_backend.user import User
from python_backend.labTypes import UserDict, JwtToken



def handleLogin():
    userFormData = request.get_json()  # parse the data being sent from frontend into JSON

    if (not isinstance(userFormData, dict)):
        return jsonify({}), HTTPStatus.BAD_REQUEST

    userEmail = userFormData.get("email")
    userPassword = userFormData.get("password")
    
    # gatekeepers
    if (not userEmail or not userPassword):  # missing email or password
        return makeMessage("Missing username or password"), HTTPStatus.BAD_REQUEST
    
    # todo replace with ORM
    try:
        database.validateCredentials(userEmail, userPassword)
    except InvalidCredentialsError:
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


def handleAccessTokenRefresh():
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
    
    
def handleLogout():
    response = make_response(makeMessage("Logged out successfully"))
    
    # clear the client's refresh token cookie
    response.set_cookie("refreshToken", "", expires=0)
    
    # alternate way to delete cookie, but requires specifics that might change after development (localhost)
    # response.delete_cookie("refreshToken", "/", "localhost")
    
    return response, HTTPStatus.OK