from flask import Flask
from flask_cors import CORS
from flask_migrate import Migrate

from python_backend.databaseSqlAlchemy import SqlAlchemyDatabase
from python_backend.databaseAbstract import Database
from python_backend.extensions import db



#==============
# Initial Setup
#==============

app = Flask("Lab Inventory")  # just a display name in the CLI

#! current configuration isn't specific and allows all methods and authorization on all routes
# configure specifics for CORS (cross origin resource sharing)
CORS(app, resources={
    r"/*": {  # all routes
        "origins": "*",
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

database: Database = SqlAlchemyDatabase()
database.initialize(app)
migrate = Migrate(app, db)



# routes reference the Flask app and must be imported after its initialization
from python_backend import routes