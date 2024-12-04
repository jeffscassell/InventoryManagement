from flask import Flask
from flask_cors import CORS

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

database = SqlAlchemyDatabase()

def init():
    database.initialize(app)

    # todo remove after development
    adminUser = {
        "email": "tyler.durden@utsa.edu",
        "firstName": "Tyler",
        "lastName": "Durden",
        "phone": "2105551234",
        "password": "Apassword!1",
        "isAdmin": True,
        "isFrozen": False
    }
    baseUser = {
        "email": "john.smith@utsa.edu",
        "firstName": "John",
        "lastName": "Smith",
        "phone": "(210) 555-1234",
        "password": "Apassword!1",
        "isAdmin": False,
        "isFrozen": False
    }
    with app.app_context():
        database.addUser(adminUser)
        database.addUser(baseUser)


# routes reference the Flask app and must be imported after its initialization
from python_backend import routes