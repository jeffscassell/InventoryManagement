from database import Database
import mysql.connector

class sqlDatabase(Database):
    """ A SQL database concrete class. """

    username: str
    password: str
    databaseConnection: mysql.connector.connection

    def __init__(self):
        # Connect to database at object creation
        self.databaseConnection = mysql.connector.connect(
            host = "localhost",
            user = "",
            password = "",
            database = "mydatabase"
        )

    def createUser(self, argument: str) -> None:
        """ Create a new record """