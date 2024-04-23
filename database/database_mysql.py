from .abstract_database_item import Database, DatabaseItem
from .exceptions import DatabaseConnectionError

import hashlib
import mysql.connector
from mysql.connector import errorcode
from pandas import DataFrame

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

    __queryResponseList: list[tuple]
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


    def isValidLogin(self, userAbc: str, userHash: str) -> bool:
        sql = "SELECT COUNT(1) AS 'can_login' FROM user WHERE user_abc=%s AND user_hash=%s"
        values = (userAbc, userHash)
        self.__sendQuery(sql, values)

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


    def __setTypeTableEntry(inventorySerial: str, columnValues: dict, subTableValues: dict):
        
        pass


    def __setInventoryEntry(self, inventoryDisplayName: str, inventoryTypeTableName: str, inventoryIsBroken: bool = 0) -> str:
        inventorySerial = self.getNewInventorySerial()
        inventoryTypeId = self.__getInventoryTypeIdByTableName(inventoryTypeTableName)
        sql = f"INSERT INTO inventory (inventory_serial, inventory_displayName, inventory_isBroken, inventory_type_id) VALUES ( %s, %s, %s, %s ))"
        data = [inventorySerial, inventoryDisplayName, inventoryIsBroken, inventoryTypeId]
        self.__sendQuery(sql,data)
        if self.__rowsAffected < 1:
            inventorySerial = None
        return inventorySerial


    def __setSubTableEntries(subTableValues: dict):

        pass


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
        sql = f"SELECT inventory_attribute_displayName WHERE inventory_attribute_name=%s"
        self.__sendQuery(sql, attributeName)
        return self.__queryResponseList[0][0]


    def __getInventoryAttributeDataType(self, attributeName: str) -> str:
        sql = f"SELECT inventory_attribute_dataType WHERE inventory_attribute_name=%s"
        self.__sendQuery(sql, attributeName)
        return self.__queryResponseList[0][0]
        

    def __getInventoryAttributeSubTableQuery(self, subTable: str) -> str:
        sql = f"SELECT inventory_attribute_secondaryTable FROM inventory_attribute WHERE inventory_attribute_name=%s"
        self.__sendQuery(sql, subTable)
        return self.__queryResponseList[0][0]
    

    def __getInventoryColumnValuesBySerial(self, inventorySerial: str) -> list:
        currentItemTypeTable = self.__getTypeByInventorySerial(inventorySerial) 
        columnList = self.__fetchInventoryColumnsByType(currentItemTypeTable)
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
    
    # def __getTypeIdByInventoryTypeByTableName(self, inventoryTypeTableName: str) -> int:
    #     sql = f"SELECT inventory_type_id FROM inventory_type WHERE inventory_type_tableName=%s"
    #     self.__sendQuery(sql, inventoryTypeTableName)
    #     return self.__queryResponseList[0][0]
    
    # def __getTypeIdByInventoryTypeByDisplayName(self, inventoryTypeDisplayName: str) -> int:
    #     sql = f"SELECT inventory_type_id FROM inventory_type WHERE inventory_type_displayName=%s"
    #     self.__sendQuery(sql, inventoryTypeDisplayName)
    #     return  self.__queryResponseList[0][0]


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


    def __getInventoryTypeIdByTableName(self, typeValue: str) -> int:
        sql = f"SELECT inventory_type_id FROM inventory_type WHERE inventory_type_tableName=%s"
        self.__sendQuery(sql, typeValue)
        return self.__queryResponseList[0][0]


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

    def readUserAbc(self, userAbc: str) -> list:
        sql = f"SELECT * FROM user WHERE user_abc=%s"
        self.__sendQuery(sql, userAbc)
        return self.__queryResponseList


    def readAllUsers() -> list[tuple]:
        sql = f""


    def update(self, obj: DatabaseItem) -> int:
        """ Update an entry in the MySQL database (update an object's values in the database). """
        
        obj.updateSqlInterface()  # update the object's mysql_properties_interface values by re-creating it
        sql = f"UPDATE {obj.sqlInterface.table} SET {obj.sqlInterface.updateString} WHERE {obj.sqlInterface.mainKeyName}=%s"
        values = obj.sqlInterface.valuesListWithoutId
        values.append(obj.sqlInterface.mainKey)
        self.__sendQuery(sql, values)
        return self.__rowsAffected


    def delete(self, obj: DatabaseItem) -> int:
        """ Delete an entry in the MySQL database. """

        sql = f"DELETE FROM {obj.sqlInterface.table} WHERE {obj.sqlInterface.mainKeyName}=%s"
        self.__sendQuery(sql, obj.sqlInterface.mainKey)
        return self.__rowsAffected


    def getNewInventorySerial(self) -> str:
        sql = "SELECT inventory_id FROM inventory ORDER BY inventory_id DESC LIMIT 1"
        self.__sendQuery(sql)
        return f"ICF{1000 + self.__queryResponseList[0][0] + 1}"

#############################
##### PRIVATE FUNCTIONS #####
#############################

    def __connect(self) -> None:
        """ Attempts to connect to the database. Raises a DatabaseConnectionError exception if there is a problem. """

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
        self.__databaseConnection = None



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
            self.__queryResponseList = self.__standardizeQueryResponse(self.__databaseCursor.fetchall())


            # changes to database are staged until committed (sounds like git...)
            self.__databaseConnection.commit()
        except mysql.connector.Error as error:
            #if error.errno == errorcode.
            print(error)
        finally:
            if self.__databaseConnection.is_connected():
                    self.__close()


    def __standardizeQueryResponse(self, queryResponse: list | tuple) -> DataFrame:
        if not isinstance(queryResponse, list):
            return list(queryResponse)
        return queryResponse

        # TODO handle empty error
        # if len(queryResponse) == 0:
        #     raise DatabaseEmptyResponseError


        # return DataFrame(queryResponse)