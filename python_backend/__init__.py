from flask import Flask
from flask_cors import CORS
from os import getenv
from dotenv import load_dotenv

from python_backend.databaseSqlAlchemy import SqlAlchemyDatabase



#==============
# Initial Setup
#==============

app = Flask("Lab Inventory")  # just a display name in the CLI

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

database: SqlAlchemyDatabase  = SqlAlchemyDatabase(app)



# routes reference the Flask app and must be imported after its initialization
from python_backend import routes