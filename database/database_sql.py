from database.database import Database
from database.user import User
from database.inventory import Inventory

import hashlib
import mysql.connector
# from mysql.connector import errorcode

class MySqlDatabase(Database):
    """
    A SQL database concrete class.
    """

    __databaseHost: str = "localhost"
    __databaseUsername: str = "webuser"
    __databasePassword: str = "changeme"
    __databaseSchema: str = "iot_lab"

    __databaseConnection: mysql.connector.connection.MySQLConnectionAbstract
    __databaseCursor: mysql.connector.connection.MySQLCursor
    __queryResponse: list[dict[str, any]]  ######### confirm this is the finalized version of what we want

    def __connect(self) -> None:
        self.__databaseConnection = mysql.connector.connect(
            host = self.__databaseHost,
            user = self.__databaseUsername,
            password = self.__databasePassword,
            database = self.__databaseSchema
        )
        self.__databaseCursor = self.__databaseConnection.cursor(dictionary=True)

    def __close(self) -> None:
        self.__databaseCursor.close()
    
    def __sendQuery(self, sql: str, values) -> None:
        """ Accepts a SQL query and an optional list of values to insert into the query. """
        self.__connect()

        # if values is None:
        #     self.__databaseCursor.execute(sql)
        # elif not isinstance(values, list):
        #     self.__databaseCursor.execute(sql, (values))
        # else: 
        #     self.__databaseCursor.execute(sql, values)
        self.__databaseCursor.execute(sql, values)
        self.__queryResponse = self.__databaseCursor.fetchall()
        self.__close()
        self.__processQueryResponse()


    def __processQueryResponse(self) -> None:
        if not isinstance(self.__queryResponse, list):
            self.__queryResponse = list(self.__queryResponse)

    ##### USER #####
    #################
        
    def canLogin(self, userId: str, userPassword: str) -> bool:
        """ Attempts to login to the Lab Inventory software with the supplied credentials.
        Returns a bool based on success/failure.

        Password is hashed before it is sent to the server. """

        # salt the password
        userPassword += "SaltYourNoodles!"

        # convert password to byte string
        bytesPassword = userPassword.encode()

        # hash the password
        hashedPassword = hashlib.sha256(bytesPassword).hexdigest()

        # should return 1 if successful, 0 if not
        sql = "SELECT COUNT(1) FROM users WHERE userId=%s AND userPassword=%s"
        values = [userId, hashedPassword]
        # values = None
        # sql = "SELECT * FROM users"
        self.__sendQuery(sql, values)

        # checks value from first record (0), in column name "COUNT(1)"
        # returns 1 if the usrename and password match, 0 if not
        return self.__queryResponse[0]["COUNT(1)"] == 1
    
    def createUser(self, user: User) -> None:
        sql = "INSERT INTO users (userId, firstName, lastName, isAdmin, userPassword, email, phoneNumber) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        values = [user.userId, user.firstName, user.lastName, user.isAdmin, user.userPassword, user.email, user.phoneNumber]
        self.__sendQuery(sql, values)

    def readUserWithId(self, userId: str) -> list[dict[str, any]]:
        sql = "SELECT * FROM users WHERE userId=%s"
        self.__sendQuery(sql, userId)
        return self.__queryResponse

    def updateUser(self, user: User):
        """ """
    
    def deleteUser(self, user: User):
        """ """

    ##### BOOK #####
    ################
    
    ##### RECORD #####
    ##################
            
    def createRecord(self, inventory: Inventory):
        """ """
   
    def readRecord(self, inventory: Inventory):
        """ """

    def updateRecord(self, inventory: Inventory):
        """ """
    
    def deleteRecord(self, inventory: Inventory):
        """ """

    ##### INVENTORY #####
    #####################