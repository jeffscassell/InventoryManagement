import jwt
import bcrypt
import base64
from flask import Response, jsonify, request
from http import HTTPStatus
import datetime
from typing import Callable, Any, Concatenate
from functools import wraps
from os import getenv
from dotenv import load_dotenv

from python_backend.user import User
from python_backend.labTypes import JwtToken, UserDict



# read JWT secrets from .env file
load_dotenv("python_backend/.env")  # read the stored file's variables into environment
ACCESS_TOKEN_SECRET = getenv("ACCESS_TOKEN_SECRET")  # read the variables from the environment
REFRESH_TOKEN_SECRET = getenv("REFRESH_TOKEN_SECRET")

if not ACCESS_TOKEN_SECRET or not REFRESH_TOKEN_SECRET:
    raise Exception("Problem retrieving JWT secrets from environment variables")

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
        
        `@app.route(...)`
        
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
            
            userData: UserDict = tokenData.get("user", {})
            user: User = User(**userData)
            
        except jwt.ExpiredSignatureError:
            return makeMessage("Access token has expired"), HTTPStatus.FORBIDDEN
        except jwt.InvalidTokenError:
            return makeMessage("Invalid access token"), HTTPStatus.UNAUTHORIZED
        
        return function(user=user, *args, **kwargs)
    
    return verifyToken


