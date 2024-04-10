from .abstracts import Database, DatabaseItem
from .exceptions import DatabaseConnectionError

import hashlib
import mysql.connector
from mysql.connector import errorcode

class MySqlDatabase(Database):
    """
    A MySQL database concrete class.

    A typical database exchange proceeds as follows:
    Application -> MySQL server: execute query (INSERT...)
    Application <- MySQL server: number of rows that will be affected by previous command
    Application -> MySQL server: commit changes to database (not actually made until this point)
    """

    __databaseHost: str = "localhost"
    __databaseUsername: str = "webuser"
    __databasePassword: str = "changeme"
    __databaseSchema: str = "iot_lab"

    __databaseConnection: mysql.connector.connection.MySQLConnection
    __databaseCursor: mysql.connector.connection.MySQLCursor

    __queryResponseList: list[tuple]  # listOfThreeRowsReturned[0] == ("abc123", "web", ...)
    __rowsAffected: int
    
        
    def isConnected(self) -> bool:
        """ Tests to determine if the database connection is functioning. Returns False if there is a
        problem, or True if it works. """
        
        try:
            self.__connect()  # raises DatabaseConnectionError if there is a problem connecting
        except DatabaseConnectionError:
            return False
        
        self.__close()
        return True

    def canLogin(self, userId: str, userPassword: str) -> bool:
        """ Attempts to login to the Lab Inventory software with the supplied credentials.
        Returns a 1 or 0 based on success/failure.

        User ID and Password are hashed before being sent to the server. """

        # hash the credentials
        singleHash = self.__saltAndHashString(userId + userPassword)
        # (too complicated for this project, but more secure) pull salt from the database
        # sessionId = salt + microTime

        sql = "SELECT COUNT(1) FROM users WHERE userId=%s AND userPassword=%s"
        values = (userId, userPassword)
        self.__sendQuery(sql, values)

        # checks value from first record (0), in first column (0)
        # returns 1 if the username and password combination are in the user table, return 0 if not
        return self.__queryResponseList[0][0] == 1
    
    def create(self, obj: DatabaseItem) -> int:
        """ Create a new entry into the MySQL database (add an object into the database). """

        sql = f"INSERT INTO {obj.sqlInterface.table} ({obj.sqlInterface.columnsString}) VALUES ({obj.sqlInterface.valuesString})"
        self.__sendQuery(sql, obj.sqlInterface.valuesList)
        return self.__rowsAffected
    
    def createWithoutId(self, obj: DatabaseItem) -> int:
        """ Create an entry in the MySQL database, without providing a primary key (it's auto-generated
        so that incrementing can occur). """

        sql =f"INSERT INTO {obj.sqlInterface.table} ({obj.sqlInterface.columnsStringWithoutId}) VALUES ({obj.sqlInterface.valuesStringWithoutId})"
        self.__sendQuery(sql, obj.sqlInterface.valuesListWithoutId)
        return self.__rowsAffected

    # def read(self, obj: DatabaseItem) -> list[tuple]:
    #     """ Read an entry from the MySQL database (get an object from the database). Typically used in
    #     conjunction with Dummy objects. """

    #     sql = f"SELECT * FROM {obj.sqlInterface.table} WHERE {obj.sqlInterface.primaryKeyName}=%s {obj.sqlInterface.conditions}"
    #     self.__sendQuery(sql, obj.sqlInterface.primaryKey)
    #     return self.__queryResponseList
    
    # def readAll(self, obj: DatabaseItem) -> list[tuple]:
    #     """ Read all entries from a specified table in the MySQL database (get all objects from a table
    #     in the database). Typically used in conjunction with Dummy objects. """

    #     sql = f"SELECT * FROM {obj.sqlInterface.table}"
    #     self.__sendQuery(sql)
    #     return self.__queryResponseList
    
    ##### USERS #####

    def readUserId(self, userId: str) -> list:
        sql = f"SELECT "

    def readAllUsers() -> list[tuple]:
        sql = f""

    def update(self, obj: DatabaseItem) -> int:
        """ Update an entry in the MySQL database (update an object's values in the database). """
        
        obj.updateSqlInterface()  # update the object's mysql_properties_interface values by re-creating it
        sql = f"UPDATE {obj.sqlInterface.table} SET {obj.sqlInterface.updateString} WHERE {obj.sqlInterface.primaryKeyName}=%s"
        values = obj.sqlInterface.valuesListWithoutId
        values.append(obj.sqlInterface.primaryKey)
        self.__sendQuery(sql, values)
        return self.__rowsAffected

    def delete(self, obj: DatabaseItem) -> int:
        """ Delete an entry in the MySQL database. """

        sql = f"DELETE FROM {obj.sqlInterface.table} WHERE {obj.sqlInterface.primaryKeyName}=%s"
        self.__sendQuery(sql, obj.sqlInterface.primaryKey)
        return self.__rowsAffected
        
#############################
##### PRIVATE FUNCTIONS #####
#############################

    def __connect(self) -> None:
        """ Attempts to connect to the database. Raises an exception if there is a problem. """

        try:
            self.__databaseConnection = mysql.connector.connect(
                host = self.__databaseHost,
                user = self.__databaseUsername,
                password = self.__databasePassword,
                database = self.__databaseSchema
            )
        except:
            self.__databaseConnection = None
            raise DatabaseConnectionError
        self.__databaseCursor = self.__databaseConnection.cursor()  # default = list[tuple]

    def __close(self) -> None:
        if self.__databaseConnection == None:
            return
        self.__databaseCursor.close()
        self.__databaseConnection.close()
    
    def __sendQuery(self, sql: str, values = None) -> None:
        """ Accepts a SQL query and an optional list of values to insert into the query. """

        # the values param must be either a list, tuple, or dict, so tuple is chosen arbitrarily
        if values is not None:
            if not isinstance(values, list) and not isinstance(values, tuple) and not isinstance(values, dict):
                values = (values,)  # trailing comma is necessary for some reason

        self.__connect()

        # TODO separate this out more
        try:
            self.__databaseCursor.execute(sql, values)

            # server tells us how many rows will be affected by the SQL command just executed, 
            # if we choose to commit (changes aren't applied yet)
            self.__rowsAffected = self.__databaseCursor.rowcount
            self.__queryResponseList = self.__databaseCursor.fetchall()
            self.__standardizeQueryResponse()
            
            # changes to database are staged until committed (sounds like git...)
            self.__databaseConnection.commit()
        except mysql.connector.Error as error:
            #if error.errno == errorcode.
            print(error)
        finally:
            if self.__databaseConnection.is_connected():
                    self.__close()

    def __standardizeQueryResponse(self) -> None:
        if not isinstance(self.__queryResponseList, list):
            self.__queryResponseList = list(self.__queryResponseList)

    def __saltAndHashString(self, text: str) -> str:
        # salt the text
        text += "SaltYourN00dles!"

        # convert normal string to byte string
        bytesText = text.encode()

        # return the hashed text
        return hashlib.sha256(bytesText).hexdigest()
