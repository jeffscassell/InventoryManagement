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

    __databaseConnection: mysql.connector.connection.MySQLConnectionAbstract
    __databaseCursor: mysql.connector.connection.MySQLCursor

    __queryResponseList: list[tuple]  # listOfThreeRowsReturned[0] == ("abc123", "web", ...)
    __rowsAffected: int
    
        
    def testConnection(self) -> bool:
        """ Perform a check to determine if the database connection is functioning. Raises a 
        DatabaseConnectionError if there is a problem, or True if it works. """
        
        self.__connect()  # raises an exception if there is a problem connecting
        self.__close()
        return True

    def canLogin(self, userId: str, userPassword: str) -> bool:
        """ Attempts to login to the Lab Inventory software with the supplied credentials.
        Returns a 1 or 0 based on success/failure.

        Password is hashed before it is sent to the server. """

        # hash the password (should this be done immediately after retrieval from the HTML form instead?)
        userPassword = self.__hashPassword(userPassword)

        sql = "SELECT COUNT(1) FROM users WHERE userId=%s AND userPassword=%s"
        values = (userId, userPassword)
        self.__sendQuery(sql, values)

        # checks value from first record (0), in first column (0)
        # returns 1 if the username and password combination are in the user table, return 0 if not
        return self.__queryResponseList[0][0] == 1


    # def create(self, obj: DatabaseItem) -> int:
    #     sql = f"INSERT INTO {obj.sqlInterface.table} ({obj.sqlInterface.columnsString}) VALUES ({obj.sqlInterface.valuesString})"
    #     self.__sendQuery(sql, obj.sqlInterface.valuesList)
    #     return self.__rowsAffected

    # def create(self, obj: DatabaseItem) -> int:
    #     sql = f"INSERT INTO inventory (inventory_id, inventory_serial, inventory_displayName, inventory_isBroken, inventory_type_id) VALUES (4, 'icf1004', 'YI Home Camera', 0, (SELECT inventory_type_id FROM inventory_type WHERE inventory_type_tableName = 'device'));"
    #     sql = f"INSERT INTO {obj.sqlInterface.table} ({self.selectInventoryTypeId(obj.sqlInterface.secondaryTable)}, {inventory_serial}, {inventory_displayName}, {inventory_isBroken}, inventory_type_id) VALUES (4, 'icf1004', 'YI Home Camera', 0, (SELECT inventory_type_id FROM inventory_type WHERE inventory_type_tableName = '{device}'));"
    #     data = f""
    #     self.__sendQuery(sql, data)
    #     return self.__rowsAffected

    def create(self, obj: DatabaseItem) -> int:
        if obj.sqlInterface.hasSubTables():
            columnsString = self.__getSubTableList()
        else:
            columnsString = obj.sqlInterface.columnsString

    
        obj.sqlInterface.buildValues()
        
        sql = f"INSERT INTO {obj.sqlInterface.table} ({columnsString}, inventory_type_id ) VALUES ({obj.sqlInterface.valuesString}, {self.selectInventoryTypeId(obj.sqlInterface.inventoryType)})"
        self.__sendQuery(sql, obj.sqlInterface.valuesList)
        return self.__rowsAffected

    def __getAllInventoryValuesByType(self,typeValue: str) -> DataFrame:
        
        pass

    
    def __getSubTableValuesBySerial(self, inventorySerial: str) -> dict:
        """
            Grabs Values in Attributes that have SubTables 
            Ex. manufacturer, network_protocol
        """
        allSubTableValues = {}
        inventoryType = self.__getTypeByInventorySerial(inventorySerial)
        subTableList = self.__getSubTableListByType(inventoryType)
        for subTable in subTableList:
            subTableQuery = self.__getInventoryAttributeSubTableQuery(subTable)
            sql = subTableQuery + "WHERE inventory_serial=%s"
            self.__sendQuery(sql, inventorySerial)
            attributeType = self.__getInventoryAttributeDataType(subTable)
            
            match attributeType:
                case "columnList":
                    subTableValue = []
                    for row in self.__queryResponseList:
                        subTableValue.append(row[0])
                case "rowList":
                    subTableValue = []
                    subTableValue = self.__queryResponseList[0]
                case "str":
                    subTableValue = ""
                    subTableValue = self.__queryResponseList[0][0]
                case "dict":
                    if len(self.__queryResponseList[0]) == 2:
                        subTableValue = {}
                        for key, value in self.__queryResponseList:
                            subTableValue[key] = value
            allSubTableValues[self.__getInventoryAttributeDisplayName(subTable)] = subTableValue
        return allSubTableValues

    def __getInventoryAttributeDisplayName(self, attributeName: str) -> str:
        sql = "SELECT inventory_attribute_displayName WHERE inventory_attribute_name=%s"
        self.__sendQuery(sql, attributeName)
        return self.__queryResponseList[0][0]

    def __getInventoryAttributeDataType(self, attributeName: str) -> str:
        sql = "SELECT inventory_attribute_dataType WHERE inventory_attribute_name=%s"
        self.__sendQuery(sql, attributeName)
        return self.__queryResponseList[0][0]
        
    def __getInventoryAttributeSubTableQuery(self, subTable: str) -> str:
        sql = "SELECT inventory_attribute_secondaryTable FROM inventory_attribute WHERE inventory_attribute_name=%s"
        self.__sendQuery(sql, subTable)
        return self.__queryResponseList[0][0]
    
    def __getInventoryColumnValuesBySerial(self, columnList: list, inventorySerial: str) -> list:
        currentItemTypeTable = self.__getTypeByInventorySerial(inventorySerial) 
        columnSQL = ""
        for columnName in columnList[:-1]:
            columnSQL += columnName + ", "
        columnSQL += columnList[-1]
        sql = f"SELECT {columnSQL} FROM {currentItemTypeTable}"
        self.__sendQuery(sql)
        return self.__queryResponseList[0]


    def __getAllInventorySerial(self) -> list:
        sql = f"SELECT inventory_serial FROM inventory ORDER BY inventory_id ASC"
        self.__sendQuery(sql)
        inventorySerialList = []
        for row in self.__queryResponseList:
            inventorySerialList.append(row[0])
        return inventorySerialList

    def __getTypeByInventorySerial(self, inventorySerial: str) -> str:
        sql = f"SELECT inventory_type_tableName FROM inventory NATURAL JOIN inventory_type WHERE inventory_serial=%s"
        self.__sendQuery(sql, inventorySerial)
        return self.__queryResponseList[0][0]
        

    def __getSubTableListByType(self, typeValue: str) -> list:
        sql = f"SELECT inventory_attribute_name FROM inventory_attribute NATURAL JOIN inventory_type WHERE inventory_attribute_secondaryTable IS NOT NULL AND inventory_type_tableName=%s"
        self.__sendQuery(sql, typeValue)
        subTableList = []
        for row in self.__queryResponseList:
            subTableList.append(row[0])
        return subTableList
    
    def __fetchInventoryColumnsByType(self, typeValue: str) -> list:
        sql = f"SELECT inventory_attribute_name FROM inventory_attribute NATURAL JOIN inventory_type WHERE inventory_attribute_secondaryTable IS NULL AND inventory_type_tableName=%s"
        self.__sendQuery(sql, typeValue)
        typeColumnList = []
        for row in self.__queryResponseList:
            typeColumnList.append(row[0])
        return typeColumnList

    def __selectInventoryTypeId(self, typeValue: str) -> int:
        sql = f"SELECT inventory_type_id FROM inventory_type WHERE inventory_type_tableName=%s"
        self.__sendQuery(sql, typeValue)
        return self.__queryResponseList[0][0]


    def createWithoutId(self, obj: DatabaseItem) -> int:
        """ Create an entry in the MySQL database, without providing a primary key (it's auto-generated
        so that incrementing can occur). """

        sql =f"INSERT INTO {obj.sqlInterface.table} ({obj.sqlInterface.columnsStringWithoutId}) VALUES ({obj.sqlInterface.valuesStringWithoutId})"
        self.__sendQuery(sql, obj.sqlInterface.valuesListWithoutId)
        return self.__rowsAffected

    def read(self, obj: DatabaseItem) -> list[tuple]:
        """ Read an entry from the MySQL database (get an object from the database). Typically used in
        conjunction with Dummy objects. """

        sql = f"SELECT * FROM {obj.sqlInterface.table} WHERE {obj.sqlInterface.primaryKeyName}=%s {obj.sqlInterface.conditions}"
        self.__sendQuery(sql, obj.sqlInterface.primaryKey)
        return self.__queryResponseList
    
    def readAll(self, obj: DatabaseItem) -> list[tuple]:
        """ Read all entries from a specified table in the MySQL database (get all objects from a table
        in the database). Typically used in conjunction with Dummy objects. """

        sql = f"SELECT * FROM {obj.sqlInterface.table}"
        self.__sendQuery(sql)
        return self.__queryResponseList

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
        try:
            self.__databaseConnection = mysql.connector.connect(
                host = self.__databaseHost,
                user = self.__databaseUsername,
                password = self.__databasePassword,
                database = self.__databaseSchema
            )
        except:
            raise DatabaseConnectionError
        self.__databaseCursor = self.__databaseConnection.cursor()  # default = list[tuple]

    def __close(self) -> None:
        self.__databaseCursor.close()
        self.__databaseConnection.close()
    
    def __sendQuery(self, sql: str, values = None) -> None:
        """ Accepts a SQL query and an optional list of values to insert into the query. """

        # the values param must be either a list, tuple, or dict, so tuple is chosen arbitrarily
        if values is not None:
            if not isinstance(values, list) and not isinstance(values, tuple) and not isinstance(values, dict):
                values = (values,)

        # may have to separate this out to more functions for more granular control in the query functions, 
        # probably dependent upon rows affected variable (indicating success/failure of queries)
        try:
            self.__connect()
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

    def __hashPassword(self, password: str) -> str:
        # salt the password
        password += "SaltYourN00dles!"

        # convert password to byte string
        bytesPassword = password.encode()

        # hash the password
        return hashlib.sha256(bytesPassword).hexdigest()
