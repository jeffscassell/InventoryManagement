from database import Database
from user import User
from inventory import Inventory

#import hashlib
import mysql.connector
from mysql.connector import errorcode

class MySqlDatabase(Database):
    """
    A SQL database concrete class.
    """

    __databaseUsername: str = "root"
    __databasePassword: str = "changeme"
    __databaseHost: str = "localhost:3306"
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
        self.__databaseCursor = self.__databaseConnection.cursor()

    def __close(self) -> None:
        self.__databaseCursor.close()
    
    def __sendQuery(self, sql: str, listOfValues: list) -> None:
        self.__connect()
        self.__databaseCursor.execute(sql, listOfValues)
        self.__processQueryResponse()
        self.__close()

    def __processQueryResponse(self) -> None:
        # temporary until i can see what is actually returned by fetchall()
        self.__queryResponse = self.__databaseCursor.fetchall()
        print(f"Query Response: {self.__queryResponse}")
        return

        listOfRows: list[tuple] = self.__databaseCursor.fetchall()
        variables = self.__databaseCursor.fetchone
        processedResponse: list[dict[str, any]] = [{}]
        for row in listOfRows:
            # how do i get the column names... hm.
            pass

        self.__queryResponse = processedResponse

    ##### USER #####
    #################
        
    def login(self, userId: str, userPassword: str) -> bool:
        """ Only hashed passwords should be passed into this function. """

        # should return 1 if successful, 0 if not
        sql = "SELECT COUNT(1) FROM users WHERE userId=%s AND password=%s"
        values = [userId, userPassword]
        self.__sendQuery(sql, values)
        return self.__queryResponse == 1  ################ confirm works
    
    def createUser(self, user: User) -> None:
        sql = "INSERT INTO users (userId, firstName, lastName, isAdmin, password, email, phoneNumber) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        values = [user.userId, user.firstName, user.lastName, user.isAdmin, user.password, user.email, user.phoneNumber]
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