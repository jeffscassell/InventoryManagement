import unittest
from database.database_mysql import MySqlDatabase
from database.dummy import Dummy
from database.user_dao import UserDao, User
from database.record_dao import RecordDao, Record
from database.device_dao import DeviceDao
from database.device import Device, DeviceType
import datetime


class DatabaseItemsTestCase(unittest.TestCase):

    def testUserInstantiation(self):
        userId = "abc123"
        firstName = "web"
        lastName = "user"
        isAdmin = 1

        # WARNING! manually creating a User this way leaves the User object's password in the clear!
        # processing must be performed on password before User creation (see: UserDao.buildUser())
        userPassword = "test"

        email = "abc123@utsa.edu"
        phoneNumber = 2105551234
        user = User(userId, firstName, lastName, isAdmin, userPassword, email, phoneNumber)
        self.assertTrue(user.userId == user.sqlInterface.primaryKey == "abc123")

        # # incorrect number of arguments
        # self.assertRaises(Exception, User(userId))

    def testRecordInstantiation(self):
        recordId = 1
        dateCheckedOut = datetime.datetime.now()
        dateCheckedIn = datetime.datetime.now()
        inventorySerial = "000005aaa"
        userId = "abc123"

        record = Record(recordId, dateCheckedOut, dateCheckedIn, inventorySerial, userId)
        self.assertTrue(record.recordId == record.sqlInterface.primaryKey == 1)

    def testDeviceInstantiation(self):
        deviceId = 1
        deviceName = "YI 1080p Home Camera"
        manufacturer = "YI"
        model = "1080p Home Camera"
        version = "2016"
        modelYear = 2016
        serialNumber = "123-45"
        deviceNotes = "It's a camera. It does camera things, but with an internet connection to China."
        deviceType = DeviceType.CAMERA

        device = Device(
            deviceId,
            deviceName,
            manufacturer,
            model,
            version,
            modelYear,
            serialNumber,
            deviceNotes,
            deviceType
        )
        self.assertTrue(device.deviceName == "YI 1080p Home Camera")
        self.assertTrue(device.sqlInterface.primaryKey == 1)

    def testInventoryInstantiation(self):
        inventorySerial = "iot-dev-npb-2.20"



class MySqlDatabaseTestCase(unittest.TestCase):
    database = MySqlDatabase()

    ################
    ##### USER #####
    ################

    # exists in the database already
    # User("abc123", "web", "user", 1, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc321@utsa.edu", 2105551234)

    user = User("abc321", "web", "user", 1, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc321@utsa.edu", 2105551234)

    def testConnectionExists(self):
        self.assertTrue(self.database.testConnection())
    
    # needs input sanitization
    def testCanLogin(self):
        self.assertTrue(self.database.canLogin("abc123", "test"))
        self.assertFalse(self.database.canLogin("abc123", "wrongpassword"))

    # def testCreateExistingUser(self):
    #     self.assertRaises(Exception, self.database.create, self.user)

    def testDatabaseUser(self):
        # create
        rowsAffected = self.database.create(self.user)
        self.assertTrue(rowsAffected == 1)

        # update
        self.user.firstName = "bob"
        rowsAffected = self.database.update(self.user)
        self.assertTrue(rowsAffected == 1)

        # read
        updatedUser = User(*self.database.read(self.user)[0])  # * unpacks the list into its individual variables
        self.assertTrue(updatedUser.firstName == self.user.firstName)

        # read all
        listOfUserRows = self.database.readAll(self.user)
        self.assertTrue(len(listOfUserRows) > 1)
        self.assertTrue(listOfUserRows[0][1] == "web")
        self.assertTrue(listOfUserRows[1][2] == "user")

        # delete
        rowsAffected = self.database.delete(self.user)
        self.assertTrue(rowsAffected == 1)

    def testReadUser(self):
        dummy = Dummy("users", "userId", "abc123")
        userList = self.database.read(dummy)
        self.assertTrue(userList[0][0] == "abc123")  # row 1, column 1
        self.assertTrue(userList[0][1] == "web")  # row 1, column 2
        self.assertTrue(userList[0][2] == "user")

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
    
    ##################
    ##### RECORD #####
    ##################
        
    # exists in the database
    # Record(1, datetime.datetime(1999, 1, 1, 12), None, "iot-123-1", "abc123")
    record = Record(9999, datetime.datetime(2000, 1, 1, 12), None, "serial1", "abc333")
        
    def testDatabaseRecord(self):
        rowsAffected = self.database.create(self.record)
        self.assertTrue(rowsAffected == 1)

        self.record.dateCheckedIn = datetime.datetime.now()
        rowsAffected = self.database.update(self.record)
        self.assertTrue(rowsAffected == 1)

        updatedRecord = Record(*self.database.read(self.record)[0])
        self.assertTrue(updatedRecord.dateCheckedIn is not None)

        listOfRows = self.database.readAll(self.record)
        self.assertTrue(len(listOfRows) > 1)

        rowsAffected = self.database.delete(self.record)
        self.assertTrue(rowsAffected == 1)

    def testReadRecordId(self):
        dummy = Dummy("records", "recordId", 1)
        listOfRows = self.database.read(dummy)
        record = Record(*listOfRows[0])
        self.assertTrue(record.recordId == record.sqlInterface.primaryKey == 1)
    
    # def testReadAllRecords(self):
    #     dummy = Dummy("records", "", "")
    #     listOfRows = self.database.readAll(dummy)
    #     self.assertTrue(len(listOfRows) > 0)

    #     record1 = Record(*listOfRows[0])
    #     self.assertTrue(record1.userId == "abc123")
    #     record2 = Record(*listOfRows[1])
    #     self.assertTrue(record2.userId == "abc321")

    ##################
    ##### DEVICE #####
    ##################
        
    device = Device(9999, "YI 1080p Home Camera", "YI", "1080p Home Camera", "2016", 2016, "123-45",
            "It's a camera. It does camera things, but with an internet connection to China.",
            DeviceType.CAMERA
        )
        
    def testDatabaseDevice(self):
        # create
        rowsAffected = self.database.create(self.device)
        self.assertTrue(rowsAffected == 1)

        # update
        self.device.manufacturer = "KAMI"
        rowsAffected = self.database.update(self.device)
        self.assertTrue(rowsAffected == 1)

        # read
        listOfRows = self.database.read(self.device)
        updatedDevice = Device(*listOfRows[0])
        self.assertTrue(updatedDevice.manufacturer == "KAMI")

        # read all

        # delete
        rowsAffected = self.database.delete(self.device)
        self.assertTrue(rowsAffected == 1)


    #####################
    ##### INVENTORY #####
    #####################
        
    def testCreateInventory(self):
        pass

    
class DaoTestCase(unittest.TestCase):

    database = MySqlDatabase()

    ##### USER #####

    userDao = UserDao(database)
    # exists in the database already
    # User("abc123", "web", "user", 1, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc321@utsa.edu", 2105551234)
    user = User("abc321", "web", "user", 1, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc321@utsa.edu", 2105551234)
    
    def testCanLogin(self):
        self.assertTrue(self.userDao.canLogin("abc123", "test"))

    def testDaoUser(self):
        # # create a User object
        # userAttributes = (
        #     "abc321",
        #     "web",
        #     "user",
        #     1,
        #     "test",
        #     "abc321@utsa.edu",
        #     2105551234
        # )
        # user = self.userDao.buildUser(*userAttributes)
        # self.assertTrue(user.userPassword == "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7")

        # add to database
        rowsAffected = self.userDao.addToDatabase(self.user)
        self.assertTrue(rowsAffected == 1)
        
        # update database item
        self.user.firstName = "John"
        self.user.lastName = "Doe"
        rowsAffected = self.userDao.updateInDatabase(self.user)
        self.assertTrue(rowsAffected == 1)

        # read updated database item
        updatedUser = self.userDao.readIdFromDatabase(self.user.userId)
        self.assertTrue(self.user.firstName == updatedUser.firstName)

        # delete database item
        rowsAffected = self.userDao.deleteFromDatabase(self.user)
        self.assertTrue(rowsAffected == 1)

#     ##### RECORD #####
        
#     recordDao = RecordDao(database)
#     record = Record(1, datetime.datetime(1999, 1, 1, 12), None, "serial1", "abc333")
        
#     def testDaoRecord(self):
#         # create
#         rowsAffected = self.recordDao.addNewRecordToDatabase(self.record)
#         self.assertTrue(rowsAffected == 1)

#         # update
#         self.record.dateCheckedIn = datetime.datetime.now()
#         rowsAffected = self.recordDao.update(self.record)  # record ID increments so won't match
#         self.assertTrue(rowsAffected == 1)

#         # read
#         record = self.recordDao.readId(1)
#         self.assertTrue(isinstance(record, Record))
#         self.assertTrue(record.dateCheckedIn is not None)

#         # delete
#         rowsAffected = self.recordDao.delete(self.record)
#         self.assertTrue(rowsAffected == 1)
        

if __name__ == "__main__":
    unittest.main()