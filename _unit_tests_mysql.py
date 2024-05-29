import unittest
import datetime

from database.attribute_validator import AttributeValidator
from database.inventory_item_attributes import InventoryItemAttributes
from database.abstract_database import Database
from database.database_mock import MockDatabase

# from database.database_mysql import MySqlDatabase
# from database.user_dao import UserDao, User
# from database.record_dao import RecordDao, Record


class AttributeValidatorTestCase(unittest.TestCase):
    
    def testValidateBook(self):
        bookProperties = {
            "title": "Linux Basics for Hackers",
            "author": "OccupyTheWeb",
            "isbn": "9781593278557",
            "edition": "1st",
            "publishYear": "2019",
            "pageCount": "211"
        }
        bookAttributes = InventoryItemAttributes(bookProperties)
        errorsDict = AttributeValidator.validateBook(bookAttributes)
        assert(len(errorsDict) == 0)

        # required book properties
        bookAttributes.setProperty("title", "")
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 1)
        bookAttributes.setProperty("title", "Linux Basics for Hackers")
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 0)

        bookAttributes.setProperty("author", "")
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 1)
        bookAttributes.setProperty("author", "OccupyTheWeb")
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 0)

        bookAttributes.setProperty("isbn", "123456789")  # 9 digits
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 1)
        bookAttributes.setProperty("isbn", "12345678901234")  # 14 digits
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 1)
        bookAttributes.setProperty("isbn", "1234567890")  # 10 digits
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 0)
        bookAttributes.setProperty("isbn", "9751593278557")  # 13 digits but invalid
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 1)
        bookAttributes.setProperty("isbn", "9781593278557")  # 13 digits and valid
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 0)
        bookAttributes.setProperty("isbn", "978 1 59 327855 7")  # 13 digits with spaces
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 0)
        bookAttributes.setProperty("isbn", "978-1-59-327855-7")  # 13 digits with dashes
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 0)

        # optional book properties
        bookAttributes.setProperty("edition", "")
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 0)

        bookAttributes.setProperty("publishYear", "")
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 0)

        bookAttributes.setProperty("pageCount", "")
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 0)

        # random non-book property
        # TODO should this raise an error?
        bookAttributes.setProperty("unknown", "something extra")
        assert(len(AttributeValidator.validateBook(bookAttributes)) == 0)


    def testValidateDevice(self):
        deviceProperties = {
            "deviceType": "Camera",
            "manufacturer": "YI",
            "model": "1080p Home Camera",
            "modelYear": "1999",
            "version": "v1.2",
            "serialNumber": "0045-1911-01",
            "ipv4": "192.168.0.1",
            "ipv6": "fe80::1",
            "mac": "00-1a-2b-3c-4d-5e"
        }
        deviceAttributes = InventoryItemAttributes(deviceProperties)
        errorsDict = AttributeValidator.validateDevice(deviceAttributes)
        assert(len(errorsDict) == 0)

        # required
        deviceAttributes.setProperty("deviceType", "")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 1)
        deviceAttributes.setProperty("deviceType", "anything")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 0)

        deviceAttributes.setProperty("manufacturer", "")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 1)
        deviceAttributes.setProperty("manufacturer", "anything")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 0)

        # optional
        deviceAttributes.setProperty("model", "")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 0)

        deviceAttributes.setProperty("modelYear", "")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 0)

        deviceAttributes.setProperty("version", "")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 0)

        deviceAttributes.setProperty("serialNumber", "")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 0)

        deviceAttributes.setProperty("ipv4", "192.")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 1)
        deviceAttributes.setProperty("ipv4", "")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 0)
        
        deviceAttributes.setProperty("ipv6", "5554:001a::5001")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 0)
        deviceAttributes.setProperty("ipv6", "")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 0)

        deviceAttributes.setProperty("mac", "00-00-00-00-00")  # 5 octets, not 6
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 1)
        deviceAttributes.setProperty("mac", "")
        assert(len(AttributeValidator.validateDevice(deviceAttributes)) == 0)


    def testValidateIO_Cable(self):
        IO_CableProperties = {
            "cableLength": "96",
            "cableType": "ethernet",
            "cableVersion": "cat6"
        }
        cableAttributes = InventoryItemAttributes(IO_CableProperties)
        errorsDict = AttributeValidator.validateIO_Cable(cableAttributes)
        assert(len(errorsDict) == 0)

        # required
        cableAttributes.setProperty("cableLength", "")
        assert(len(AttributeValidator.validateIO_Cable(cableAttributes)) == 1)
        cableAttributes.setProperty("cableLength", "12")
        assert(len(AttributeValidator.validateIO_Cable(cableAttributes)) == 0)

        cableAttributes.setProperty("cableType", "")
        assert(len(AttributeValidator.validateIO_Cable(cableAttributes)) == 1)
        cableAttributes.setProperty("cableType", "power")
        assert(len(AttributeValidator.validateIO_Cable(cableAttributes)) == 0)
        
        # optional
        cableAttributes.setProperty("cableVersion", "")
        assert(len(AttributeValidator.validateIO_Cable(cableAttributes)) == 0)


    def testValidateEquipment(self):
        equipmentProperties = {
            "equipmentType": "IoT CTF",
            "description": "For use in the IoT lab's CTF event",
            "manufacturer": "Winnie the Pooh"
        }
        equipmentAttributes = InventoryItemAttributes(equipmentProperties)
        errorsDict = AttributeValidator.validateEquipment(equipmentAttributes)
        assert(len(errorsDict) == 0)

        equipmentAttributes.setProperty("equipmentType", "")
        assert(len(AttributeValidator.validateEquipment(equipmentAttributes)) == 1)
        equipmentAttributes.setProperty("equipmentType", "IoT CTF Kit")
        assert(len(AttributeValidator.validateEquipment(equipmentAttributes)) == 0)

        equipmentAttributes.setProperty("description", "")
        assert(len(AttributeValidator.validateEquipment(equipmentAttributes)) == 0)

        equipmentAttributes.setProperty("manufacturer", "")
        assert(len(AttributeValidator.validateEquipment(equipmentAttributes)) == 0)


# class DatabaseItemsTestCase(unittest.TestCase):

    # def testUserInstantiation(self):
    #     userAbc = "abc123"
    #     firstName = "web"
    #     lastName = "user"
    #     isAdmin = 1

    #     # NOTE: the hash is normally calculated in the UserDao.__saltAndHashString() method
    #     # this is just a sample so the field isn't empty. normally it is a 64-character SHA256 hash
    #     userHash = "test"

    #     email = "abc123@utsa.edu"
    #     phoneNumber = 2105551234
    #     user = User(userAbc, firstName, lastName, isAdmin, userHash, email, phoneNumber)
    #     self.assertTrue(user.userAbc == user.sqlInterface.mainKey == "abc123")

        # # incorrect number of arguments
        # self.assertRaises(Exception, User(userId))

    # def testRecordInstantiation(self):
    #     recordId = 1  # this is normally not manually created, and is instead generated by the DB
    #     dateCheckedOut = datetime.date.today()  # for more granular auditing this can be a datetime.datetime instead
    #     dateDue = dateCheckedOut + datetime.timedelta(weeks=2)
    #     dateCheckedIn = datetime.date.today()
    #     inventorySerial = "000005aaa"
    #     userId = "abc123"

    #     record = Record(recordId, dateCheckedOut, dateDue, dateCheckedIn, inventorySerial, userId)
    #     self.assertTrue(record.recordId == record.sqlInterface.primaryKey == 1)

    # def testInventoryItemInstantiation(self):
    #     itemDictionary = {
    #         "deviceId":1,
    #         "deviceName":"YI 1080p Home Camera",
    #         "manufacturer":"YI",
    #         "model":"1080p Home Camera",
    #         "version":"2016",
    #         "modelYear":2016,
    #         "serialNumber":"123-45",
    #         "deviceNotes":"It's a camera. It does camera things, but with an internet connection to China.",
    #         "deviceType":something
    #     }

        

    #     device = InventoryItem
    #     self.assertTrue(device.deviceName == "YI 1080p Home Camera")
    #     self.assertTrue(device.sqlInterface.primaryKey == 1)



# class MySqlDatabaseTestCase(unittest.TestCase):
#     database = MySqlDatabase()

#     ################
#     ##### USER #####
#     ################

#     # exists in the database already
#     # existingUser = User("abc123", "web", "user", 1, "2137c61db691500a69f58e662eef6328baa7cf010562bee72da1092059c10bc2", "abc123@utsa.edu", 2105551234)

#     # newUser = User("abc321", "web", "user", 1, "passwordhash", "abc321@utsa.edu", 2105551234)


#     def testConnectionExists(self):
#         self.assertTrue(self.database.isConnected())
    

#     # needs input sanitization
#     def testCanLogin(self):
#         # self.assertTrue(self.database.canLogin(self.existingUser.userAbc, self.existingUser.userHash))
#         self.assertTrue(self.database.isValidLogin("abc123", "2137c61db691500a69f58e662eef6328baa7cf010562bee72da1092059c10bc2"))
#         self.assertFalse(self.database.isValidLogin("abc123", "wrongpassword"))


    # def testCreateExistingUser(self):
    #     self.assertRaises(Exception, self.database.create, self.user)


    # def testDatabaseUser(self):
    #     listOfUserValueTuples =  self.database.readUserAbc(self.newUser.userAbc)
    #     if len(listOfUserValueTuples) != 0 :
    #         self.database.delete(self.newUser)

    #     # create
    #     rowsAffected = self.database.create(self.newUser)
    #     self.assertTrue(rowsAffected == 1)

    #     # update
    #     self.newUser.firstName = "bob"
    #     rowsAffected = self.database.update(self.newUser)
    #     self.assertTrue(rowsAffected == 1)

    #     # read
    #     updatedUser = User(*self.database.readUserAbc(self.newUser.userAbc))  # * unpacks the list into its individual variables
    #     self.assertTrue(updatedUser.firstName == self.newUser.firstName)

    #     # read all
    #     listOfUserValueTuples = self.database.readAllUsers()
    #     self.assertTrue(len(listOfUserValueTuples) > 1)
    #     self.assertTrue(listOfUserValueTuples[0][1] == "bob")
    #     self.assertTrue(listOfUserValueTuples[0][2] == "user")

    #     # delete
    #     rowsAffected = self.database.delete(self.newUser)
    #     self.assertTrue(rowsAffected == 1)


    # def testReadUser(self):
    #     dummy = DatabaseItemDummy("users", "userId", "abc123")
    #     userList = self.database.read(dummy)
    #     self.assertTrue(userList[0][0] == "abc123")  # row 1, column 1
    #     self.assertTrue(userList[0][1] == "web")  # row 1, column 2
    #     self.assertTrue(userList[0][2] == "user")


    # # should probably limit how many users we can read at a time
    # # actually, do we really need these functions for handling multiple at once...?
    # # def testReadMultiUserWithIds(self):
    # #     listOfUserRows = self.database.readMultiUserWithIds(("abc123", "abc124"))
    # #     self.assertTrue(len(listOfUserRows) == 2)
    # #     self.assertTrue(listOfUserRows[0][1] == "web")
    # #     self.assertTrue(listOfUserRows[1][2] == "user")


    # # should probably impose a limit here too
    # # def testDeleteMultiUser(self):
    # #     rowsAffected = self.database.deleteMultiUser(self.user, self.user2)
    # #     self.assertTrue(rowsAffected == 2)
    
    # ##################
    # ##### RECORD #####
    # ##################
        
    # # exists in the database
    # # Record(1, datetime.datetime(1999, 1, 1), None, "iot-123-1", "abc123")
    # record = Record(9999, datetime.date(2000, 1, 1), datetime.date(2000, 2, 1), None, "serial1", "abc333")
        
    # def testDatabaseRecord(self):

    #     listOfExistingRecordRows =  self.database.read(self.record)
    #     if len(listOfExistingRecordRows) != 0 :
    #         self.database.delete(self.record)


    #     rowsAffected = self.database.create(self.record)
    #     self.assertTrue(rowsAffected == 1)

    #     self.record.dateCheckedIn = datetime.datetime.now()
    #     rowsAffected = self.database.update(self.record)
    #     self.assertTrue(rowsAffected == 1)

    #     updatedRecord = Record(*self.database.read(self.record)[0])
    #     self.assertTrue(updatedRecord.dateCheckedIn is not None)

    #     listOfRows = self.database.readAll(self.record)
    #     self.assertTrue(len(listOfRows) > 0)

    #     rowsAffected = self.database.delete(self.record)
    #     self.assertTrue(rowsAffected == 1)

    # def testReadRecordId(self):
    #     dummy = DatabaseItemDummy("records", "recordId", 1)
    #     listOfRows = self.database.read(dummy)
    #     record = Record(*listOfRows[0])
    #     self.assertTrue(record.recordId == record.sqlInterface.primaryKey == 1)
    
    # def testReadAllRecords(self):
    #     dummy = Dummy("records", "", "")
    #     listOfRows = self.database.readAll(dummy)
    #     self.assertTrue(len(listOfRows) > 0)

    #     record1 = Record(*listOfRows[0])
    #     self.assertTrue(record1.userId == "abc123")
    #     record2 = Record(*listOfRows[1])
    #     self.assertTrue(record2.userId == "abc321")

    # ##################
    # ##### DEVICE #####
    # ##################
        
    # device = Device(9999, "YI 1080p Home Camera", "YI", "1080p Home Camera", 2016, "2016", "123-45",
    #         "It's a camera. It does camera things, but with an internet connection to China.",
    #         DeviceType.CAMERA
    #     )
        
    # def testDatabaseDevice(self):

    #     listOfExistingDeviceRows =  self.database.read(self.device)
    #     if len(listOfExistingDeviceRows) != 0 :
    #         self.database.delete(self.device)

    #     # create
    #     rowsAffected = self.database.create(self.device)
    #     self.assertTrue(rowsAffected == 1)

    #     # update
    #     self.device.manufacturer = "KAMI"
    #     rowsAffected = self.database.update(self.device)
    #     self.assertTrue(rowsAffected == 1)

    #     # read
    #     listOfRows = self.database.read(self.device)
    #     updatedDevice = Device(*listOfRows[0])
    #     self.assertTrue(updatedDevice.manufacturer == "KAMI")

    #     # read all

    #     # delete
    #     rowsAffected = self.database.delete(self.device)
    #     self.assertTrue(rowsAffected == 1)


    #####################
    ##### INVENTORY #####
    #####################
        
    # def testCreateInventory(self):
    #     pass

    
# class DaoTestCase(unittest.TestCase):

#     database = MySqlDatabase()

#     ##### USER #####

#     userDao = UserDao(database)
#     # exists in the database already
#     # User("abc123", "web", "user", 1, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc321@utsa.edu", 2105551234)
#     user = User("abc321", "web", "user", 1, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc321@utsa.edu", 2105551234)
    
#     def testCanLogin(self):
#         self.assertTrue(self.userDao.canLogin("abc123", "test"))

#     def testDaoUser(self):
#         # # create a User object
#         # userAttributes = (
#         #     "abc321",
#         #     "web",
#         #     "user",
#         #     1,
#         #     "test",
#         #     "abc321@utsa.edu",
#         #     2105551234
#         # )
#         # user = self.userDao.buildUser(*userAttributes)
#         # self.assertTrue(user.userPassword == "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7")
#         userTest = self.userDao.getUserFromId("abc321")
#         if isinstance(userTest, User):
#             self.userDao.deleteFromDatabase(userTest)


#         # add to database
#         rowsAffected = self.userDao.addToDatabase(self.user)
#         self.assertTrue(rowsAffected == 1)
        
#         # update database item
#         self.user.firstName = "John"
#         self.user.lastName = "Doe"
#         rowsAffected = self.userDao.updateInDatabase(self.user)
#         self.assertTrue(rowsAffected == 1)

#         # read updated database item
#         updatedUser = self.userDao.getUserFromId(self.user.userId)
#         self.assertTrue(self.user.firstName == updatedUser.firstName)

#         # delete database item
#         rowsAffected = self.userDao.deleteFromDatabase(self.user)
#         self.assertTrue(rowsAffected == 1)

    ##### RECORD #####
        
    # recordDao = RecordDao(database)
    # record = Record(1, datetime.date(1999, 1, 1), datetime.date(1999, 2, 1), None, "serial1", "abc333")
        
    # def testDaoRecord(self):
    #     # create
    #     rowsAffected = self.recordDao.addRecordToDatabase(self.record)
    #     self.assertTrue(rowsAffected == 1)

    #     # update
    #     self.record.dateCheckedIn = datetime.datetime.now()
    #     rowsAffected = self.recordDao.update(self.record)  # record ID increments so won't match
    #     self.assertTrue(rowsAffected == 1)

    #     # read
    #     record = self.recordDao.readId(1)
    #     self.assertTrue(isinstance(record, Record))
    #     self.assertTrue(record.dateCheckedIn is not None)

    #     # delete
    #     rowsAffected = self.recordDao.delete(self.record)
    #     self.assertTrue(rowsAffected == 1)
        

if __name__ == "__main__":
    unittest.main()