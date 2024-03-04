from database.database import Database
from database.user import User
from database.record import Record
from database.picture import Picture
from database.location import Location
from database.project import Project
from database.inventory import Inventory
from database.device import Device
from database.io_cable import IO_Cable
from database.book import Book
from database.equipment import Equipment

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

    __queryResponse: list[dict[str, any]]  # listOfThreeRowsReturned[2]["userId"] == "abc123"
    __rowsAffected: int

    #############################
    ##### PRIVATE FUNCTIONS #####
    #############################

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
        password += "SaltYourN00dles!"

        # convert password to byte string
        bytesPassword = password.encode()

        # hash the password
        return hashlib.sha256(bytesPassword).hexdigest()
    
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
            self.__queryResponse = self.__databaseCursor.fetchall()
            self.__processQueryResponse()
            
            # changes to database are staged until committed (sounds like git...)
            self.__databaseConnection.commit()
        except mysql.connector.Error as error:
            #if error.errno == errorcode.
            print(error)
        finally:
            if self.__databaseConnection.is_connected():
                self.__close()

    def __processQueryResponse(self) -> None:
        if not isinstance(self.__queryResponse, list):
            self.__queryResponse = list(self.__queryResponse)

    def __getValuesListFor(self, obj) -> list:
        valuesList = []
        for objectAttributeValue in obj.__dict__.values():
            valuesList.append(objectAttributeValue)

        return valuesList
    
    def __getValuesListWithoutIdFor(self, obj) -> list:
        valuesList = []
        index = 0
        for objectAttributeValue in obj.__dict__.values():
            if index == 0:
                # skip the ID attribute (should always be the first)
                index = 1
            else:
                valuesList.append(objectAttributeValue)
        return valuesList
    
    def __buildSqlReadAllStringForTable(self, table: str) -> str:
        return f"SELECT * FROM {table}"
    
    def __buildSqlCreateStringForTable(self, table: str, obj) -> str:

        def getColumnsStringOf(obj) -> str:
            columnsString = ""

            index = 0
            for objectAttribute in obj.__dict__:
                if index == 0:
                    # comment to skip the ID attribute (should always be the first one)
                    columnsString = objectAttribute
                    index = 1
                else: 
                    columnsString += f", {objectAttribute}"
            
            return columnsString
        
        def getValuesStringFor(obj) -> str:
            valuesString = "%s"
            for x in range(len(obj.__dict__) - 1):
                valuesString += ", %s"
            return valuesString
    
        sqlCreate = f"INSERT INTO {table} ({getColumnsStringOf(obj)}) VALUES ({getValuesStringFor(obj)})"
        return sqlCreate

    # automate string creation
    # def readUserWithId(self, userId: str) -> list[dict]:
    #     sql = "SELECT * FROM users WHERE userId=%s"
    #     self.__sendQuery(sql, userId)
    #     return self.__queryResponse
    # def updateUser(self, user: User) -> int:
    #     sql = "UPDATE users SET firstName=%s, lastName=%s, isAdmin=%s, userPassword=%s, email=%s, phoneNumber=%s WHERE userId=%s"
    #     values = (user.firstName, user.lastName, user.isAdmin, user.userPassword, user.email, user.phoneNumber, user.userId)
    #     self.__sendQuery(sql, values)
    #     return self.__rowsAffected
    # def __buildSqlUpdateStringForTable(self, table: str, obj) -> str:
    #     sqlUpdateString = "SELECT * FROM {table} WHERE {id}=%s"
    #     return sqlUpdateString

    ################
    ##### USER #####
    ################
        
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
        # returns 1 if the username and password combination are in the user table, return 0 if not
        return self.__queryResponse[0]["COUNT(1)"] == 1
    
    def createUser(self, user: User) -> int:
        # hash password before sending to database
        user.userPassword = self.__hashPassword(user.userPassword)

        sql = self.__buildSqlCreateStringForTable("users", user)
        self.__sendQuery(sql, self.__getValuesListFor(user))
        return self.__rowsAffected

    def readUserWithId(self, userId: str) -> list[dict]:
        sql = "SELECT * FROM users WHERE userId=%s"
        self.__sendQuery(sql, userId)
        return self.__queryResponse
    
    def readAllUsers(self) -> list[dict]:
        sql = self.__buildSqlReadAllStringForTable("users")
        self.__sendQuery(sql)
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

    def updateUser(self, user: User) -> int:
        sql = "UPDATE users SET firstName=%s, lastName=%s, isAdmin=%s, userPassword=%s, email=%s, phoneNumber=%s WHERE userId=%s"
        values = (user.firstName, user.lastName, user.isAdmin, user.userPassword, user.email, user.phoneNumber, user.userId)
        self.__sendQuery(sql, values)
        return self.__rowsAffected
    
    def deleteUser(self, user: User) -> int:
        sql = "DELETE FROM users WHERE userId=%s"
        self.__sendQuery(sql, user.userId)
        return self.__rowsAffected
    
    ##################
    ##### RECORD #####
    ##################
            
    def createRecord(self, record: Record) -> int:
        sql = self.__buildSqlCreateStringForTable("records", record)
        values = self.__getValuesListFor(record)
        self.__sendQuery(sql, values)
        return self.__rowsAffected
   
    def readRecordWithId(self, recordId: str) -> list[dict]:
        sql = "SELECT * FROM records WHERE recordId=%s"
        self.__sendQuery(sql, recordId)
        return self.__queryResponse

    def readAllRecords(self) -> list[dict]:
        sql = self.__buildSqlReadAllStringForTable("records")
        self.__sendQuery(sql)
        return self.__queryResponse

    def updateRecord(self, record: Record) -> int:
        sql = "UPDATE records SET userId=%s, inventorySerial=%s, dateCheckedOut=%s, dateCheckedIn=%s WHERE recordId=%s"
        values = (record.user.userId, record.inventory.inventorySerial, record.dateCheckedOut, record.dateCheckedIn, record.recordId)
        self.__sendQuery(sql, values)
        return self.__rowsAffected
    
    def deleteRecord(self, record: Record) -> int:
        sql = "DELETE FROM records WHERE recordId=%s"
        self.__sendQuery(sql, record.recordId)
        return self.__rowsAffected

    ################
    ##### BOOK #####
    ################
            
    def createBook(self, book: Book) -> int:
        sql = self.__buildSqlCreateStringForTable("books", book)
        values = self.__getValuesListFor(book)
        self.__sendQuery(sql, values)
        return self.__rowsAffected
   
    def readBookWithId(self, bookId: str) -> list[dict]:
        sql = "SELECT * FROM books WHERE bookId=%s"
        self.__sendQuery(sql, bookId)
        return self.__queryResponse

    def readAllBooks(self) -> list[dict]:
        sql = "SELECT * FROM books"
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def updateBook(self, book: Book) -> int:
        sql = "UPDATE books SET author=%s, title=%s, publishYear=%s, pageCount=%s, isbn=%s WHERE bookId=%s"
        values = (book.author, book.title, book.publishYear, book.pageCount, book.isbn, book.bookId)
        self.__sendQuery(sql, values)
        return self.__rowsAffected
    
    def deleteBook(self, book: Book) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected

    ##################
    ##### DEVICE #####
    ##################
    
    def createDevice(self, device: Device) -> int:
        sql = "INSERT INTO devices (deviceId, deviceName, manufacturer, model, version, modelYear, serialNumber, hasWifi, hasBluetooth, hasZigbee, hasCamera, hasMicrophone, ipAddress, macAddress, notes, deviceType) VALUES (deviceId=%s, deviceName=%s, manufacturer=%s, model=%s, version=%s, modelYear=%s, serialNumber=%s, deviceNotes=%s, deviceType=%s, hasWifi=%s, hasBluetooth=%s, hasZigbee=%s, hasCamera=%s, hasMicrophone=%s))"
        values = device.getAttributeList()
        return self.__sendQuery(sql, values)
   
    def readDeviceWithId(self, deviceId: str) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def readAllDevices(self) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def updateDevice(self, device: Device) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
    
    def deleteDevice(self, device: Device) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
        
    ####################
    ##### IO_CABLE #####
    ####################
            
    def createIO_Cable(self, io_cable: IO_Cable) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
   
    def readIO_CableWithId(self, io_cableId: str) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def readAllIO_Cables(self) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def updateIO_Cable(self, io_cable: IO_Cable) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
    
    def deleteIO_Cable(self, io_cable: IO_Cable) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
        
    ###################
    ##### PROJECT #####
    ###################
            
    def createProject(self, project: Project) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
   
    def readProjectWithId(self, projectId: str) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def readAllProjects(self) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def updateProject(self, project: Project) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
    
    def deleteProject(self, project: Project) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
    
    ####################
    ##### LOCATION #####
    ####################
            
    def createLocation(self, location: Location) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
   
    def readLocationWithId(self, locationId: str) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def readAllLocations(self) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def updateLocation(self, location: Location) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
    
    def deleteLocation(self, location: Location) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
        
    ###################
    ##### PICTURE #####
    ###################
            
    def createPicture(self, picture: Picture) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
   
    def readPictureWithId(self, pictureId: str) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def readAllPictures(self) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def updatePicture(self, picture: Picture) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
    
    def deletePicture(self, picture: Picture) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
        
    #####################
    ##### EQUIPMENT #####
    #####################
            
    def createEquipment(self, equipment: Equipment) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
   
    def readEquipmentWithId(self, equipmentId: str) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def readAllEquipment(self) -> list[dict]:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__queryResponse

    def updateEquipment(self, equipment: Equipment) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected
    
    def deleteEquipment(self, equipment: Equipment) -> int:
        sql = ""
        values = ""
        self.__sendQuery(sql, values)
        return self.__rowsAffected