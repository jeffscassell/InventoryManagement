from database import Database
from user import User
from inventory import Inventory
import mysql.connector
from mysql.connector import errorcode

class SqlDatabase(Database):
    """
    A SQL database concrete class.
    """

    databaseConnection: mysql.connector.connection.MySQLConnectionAbstract
    databaseCursor: mysql.connector.connection.MySQLCursor

    def __init__(self):
        # Connect to database at object creation
        try:
            ""
        except mysql.connector.Error as error:
            if error.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                # couldn't connect to MySQL server using username/password
                pass

    def connect(self) -> None:
        self.databaseConnection = mysql.connector.connect(
            host = "localhost:3306",
            user = "root",
            password = "changeme",
            database = "iot_lab"
        )
        self.databaseCursor = self.databaseConnection.cursor()

    ##### USERS #####
    
    def createUser(self, user: User):
        """ Create a new user in the lab_personnel table of the database. """

        tableFields = "lab_personnel_id, lab_personnel_first_name, lab_personnel_last_name, lab_personnel_admin, lab_personnel_password"
        sql = f"INSERT INTO lab_personnel ({tableFields}) VALUES (?, ?, ?, ?, ?)"  # what are the relevant %s fields for the other data types?
        values = (user.userId, user.firstName, user.lastName, user.admin, user.password)

        self.databaseCursor.execute(sql, values)

    def readUser(self, user: User):
       """ Read a user from the lab_personnel table of the database. """ 

    def updateUser(self, user: User):
        """ """
    
    def deleteUser(self, user: User):
        """ """

    ##### INVENTORY #####
            
    def createRecord(self, inventory: Inventory):
        """ """
   
    def readRecord(self, inventory: Inventory):
        """ """

    def updateRecord(self, inventory: Inventory):
        """ """
    
    def deleteRecord(self, inventory: Inventory):
        """ """