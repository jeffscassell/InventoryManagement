from database.database import Database
from database.user import User
from database.inventory import Inventory

import hashlib
import mysql.connector
from mysql.connector import errorcode

class MySqlDatabase(Database):
    """
    A SQL database concrete class.

    A typical database exchange proceeds as follows:
    Application -> MySQL server: execute query (INSERT...)
    Application <- MySQL server: number of rows that will be affected by previous command
    Application -> MySQL server: commit changes to database (not actually permanent to this point)
    """

    __databaseHost: str = "localhost"
    __databaseUsername: str = "webuser"
    __databasePassword: str = "changeme"
    __databaseSchema: str = "iot_lab"

    __databaseConnection: mysql.connector.connection.MySQLConnectionAbstract
    __databaseCursor: mysql.connector.connection.MySQLCursor
    __queryResponse: list[dict[str, any]]
    __rowsAffected: int


    def __connect(self) -> None:
        self.__databaseConnection = mysql.connector.connect(
            host = self.__databaseHost,
            user = self.__databaseUsername,
            password = self.__databasePassword,
            database = self.__databaseSchema
        )
        self.__databaseCursor = self.__databaseConnection.cursor(dictionary=True)  # default = list[tuple]

    def __close(self) -> None:
        self.__databaseCursor.close()
        self.__databaseConnection.close()

    def __hashPassword(self, password: str) -> str:
        # salt the password
        password += "SaltYourNoodles!"

        # convert password to byte string
        bytesPassword = password.encode()

        # hash the password
        return hashlib.sha256(bytesPassword).hexdigest()
    
    def __sendQuery(self, sql: str, values = None) -> None:
        """ Accepts a SQL query and an optional list of values to insert into the query. """

        # may have to separate this out to more functions for more granular control in the query functions, 
        # probably dependent upon rows affected variable (indicating success/failure of queries)
        try:
            self.__connect()
            self.__databaseCursor.execute(sql, values)

            # server tells us how many rows will be affected by the SQL command just executed, 
            # if we choose to commit (changes aren't applied yet)
            self.__rowsAffected = self.__databaseCursor.rowcount
            
            # changes to database are staged until committed (sounds like git...)
            self.__databaseConnection.commit()
            self.__queryResponse = self.__databaseCursor.fetchall()
        except mysql.connector.Error as error:
            #if error.errno == errorcode.
            print(error)
        finally:
            if self.__databaseConnection.is_connected():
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

        # hash the password
        userPassword = self.__hashPassword(userPassword)

        # should return 1 if successful, 0 if not
        sql = "SELECT COUNT(1) FROM users WHERE userId=%s AND userPassword=%s"
        values = (userId, userPassword)
        self.__sendQuery(sql, values)

        # checks value from first record (0), in column name "COUNT(1)"
        # returns 1 if the username and password match, 0 if not
        return self.__queryResponse[0]["COUNT(1)"] == 1
    
    def createUser(self, user: User) -> int:
        # hash password before sending to database
        user.userPassword = self.__hashPassword(user.userPassword)

        sql = "INSERT INTO users (userId, firstName, lastName, isAdmin, userPassword, email, phoneNumber) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        self.__sendQuery(sql, user.getAttributeList())
        return self.__rowsAffected

    def readUserWithId(self, userId: str) -> list[dict[str, any]]:
        sql = "SELECT * FROM users WHERE userId=%s"
        self.__sendQuery(sql, userId)
        return self.__queryResponse
    
    # def readMultiUserWithIds(self, listOfUserIds: list[str]) -> list[dict]:
    #     sql = "SELECT * FROM users WHERE userId=%s"
    #     values = []
    #     values.append(listOfUserIds.pop())

    #     for userId in listOfUserIds:
    #         sql += " OR userId=%s"
    #         values.append(userId)
        
    #     self.__sendQuery(sql, values)
    #     return self.__queryResponse

    def updateUser(self, user: User):
        sql = ""

    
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