import unittest
from database_sql import MySqlDatabase
from dummy import Dummy
from user_dao import UserDao, User
from record_dao import RecordDao, Record
import datetime

##### GLOBALS #####
## USER ##

# exist in the database
user1 = User("abc123", "web", "user", 1, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc123@utsa.edu", 2105551234)
user2 = User("abc321", "web", "user", 0, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc321@utsa.edu", 2105551234)
# does not exist in the database
user3 = User("abc333", "web", "user", 0, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc333@utsa.edu", 2105551234)

## RECORD ##

# exist in database
record1 = Record(1, datetime.datetime(1977, 7, 7, 12), None, "iot555-1", "abc123")
record2 = Record(2, datetime.datetime(1988, 8, 8, 12), datetime.datetime(1988, 9, 8, 12), "iot-2-123", "abc321")
# does not exist in the database
record3 = Record(3, datetime.datetime(1999, 1, 1, 12), None, "idk1", "abc333")

class DatabaseItemsTestCase(unittest.TestCase):

    def testUserInstantiation(self):
        userId = "abc123"
        firstName = "web"
        lastName = "user"
        isAdmin = 1

        # WARNING! creating a User this way leaves the password in the clear
        # processing must be performed on password before User creation (see: MySqlDatabase.__hashPassword())
        userPassword = "test"

        email = "abc123@utsa.edu"
        phoneNumber = 2105551234
        user = User(userId, firstName, lastName, isAdmin, userPassword, email, phoneNumber)
        self.assertTrue(user.userId == user.sqlProperties.primaryKey == "abc123")

        # # incorrect number of arguments
        # self.assertRaises(Exception, User(userId))

    def testRecordInstantiation(self):
        recordId = 1
        dateCheckedOut = datetime.datetime.now()
        dateCheckedIn = datetime.datetime.now()
        inventorySerial = "000005aaa"
        userId = "abc123"

        record = Record(recordId, dateCheckedOut, dateCheckedIn, inventorySerial, userId)
        self.assertTrue(record.recordId == record.sqlProperties.primaryKey == 1)

    def testDeviceInstantiation(self):
        pass


class MySqlDatabaseTestCase(unittest.TestCase):
    database = MySqlDatabase()

    ################
    ##### USER #####
    ################

    # needs input sanitization
    def testCanLogin(self):
        self.assertTrue(self.database.canLogin("abc123", "test"))
        self.assertFalse(self.database.canLogin("abc123", "wrongpassword"))

    # def testCreateExistingUser(self):
    #     self.assertRaises(Exception, self.database.create, self.user1)

    def testCreateReadUpdateDeleteUser(self):
        # create
        rowsAffected = self.database.create(user3)
        self.assertTrue(rowsAffected == 1)

        # update
        user3.firstName = "bob"
        rowsAffected = self.database.update(user3)
        self.assertTrue(rowsAffected == 1)

        # read
        newUser = User(*self.database.read(user3)[0])  # * unpacks the list into its individual variables
        self.assertTrue(newUser.firstName == user3.firstName)

        # delete
        rowsAffected = self.database.delete(user3)
        self.assertTrue(rowsAffected == 1)

    def testReadUser(self):
        dummy = Dummy("users", "userId", "abc123")
        userList = self.database.read(dummy)
        self.assertTrue(userList[0][0] == "abc123")  # row 1, column 1
        self.assertTrue(userList[0][1] == "web")  # row 1, column 2
        self.assertTrue(userList[0][2] == "user")

    def testReadAllUsers(self):
        dummy = Dummy("users", "", "")
        listOfUserRows = self.database.readAll(dummy)
        self.assertTrue(len(listOfUserRows) > 1)
        self.assertTrue(listOfUserRows[0][1] == "web")
        self.assertTrue(listOfUserRows[1][2] == "user")

    # # should probably limit how many users we can read at a time
    # # actually, do we really need these functions for handling multiple at once...?
    # # def testReadMultiUserWithIds(self):
    # #     listOfUserRows = self.database.readMultiUserWithIds(("abc123", "abc124"))
    # #     self.assertTrue(len(listOfUserRows) == 2)
    # #     self.assertTrue(listOfUserRows[0][1] == "web")
    # #     self.assertTrue(listOfUserRows[1][2] == "user")

    # # should probably impose a limit here too
    # # def testDeleteMultiUser(self):
    # #     rowsAffected = self.database.deleteMultiUser(self.user1, self.user2)
    # #     self.assertTrue(rowsAffected == 2)
    
    ##################
    ##### RECORD #####
    ##################
        
    def testCreateUpdateDeleteRecord(self):
        rowsAffected = self.database.create(record3)
        self.assertTrue(rowsAffected == 1)

        record3.dateCheckedIn = datetime.datetime(1999, 1, 1, 13)
        rowsAffected = self.database.update(record3)
        self.assertTrue(rowsAffected == 1)

        newRecord = Record(*self.database.read(record3)[0])
        self.assertTrue(newRecord.dateCheckedIn is not None)

        rowsAffected = self.database.delete(record3)
        self.assertTrue(rowsAffected == 1)

    def testReadRecordId(self):
        dummy = Dummy("records", "recordId", 1)
        listOfRows = self.database.read(dummy)
        record = Record(*listOfRows[0])
        self.assertTrue(record.recordId == record.sqlProperties.primaryKey == 1)
    
    def testReadAllRecords(self):
        dummy = Dummy("records", "", "")
        listOfRows = self.database.readAll(dummy)
        self.assertTrue(len(listOfRows) > 1)

        record1 = Record(*listOfRows[0])
        self.assertTrue(record1.userId == "abc123")
        record2 = Record(*listOfRows[1])
        self.assertTrue(record2.userId == "abc321")

    
class DaoTestCase(unittest.TestCase):
    database = MySqlDatabase()
    userDao = UserDao(database)
    recordDao = RecordDao(database)

    ##### USER #####

    def testCanLogin(self):
        self.assertTrue(self.userDao.canLogin("abc123", "test"))

    def testCreateAndDeleteUser(self):
        rowsAffected = self.userDao.create(user3)
        self.assertTrue(rowsAffected == 1)
        rowsAffected = self.userDao.delete(user3)
        self.assertTrue(rowsAffected == 1)
    
    def testReadUserId(self):
        user = self.userDao.readId("abc123")
        self.assertIsInstance(user, User)

    def testUpdateUser(self):
        user1.firstName = "John"
        user1.lastName = "Doe"
        rowsAffected = self.userDao.update(user1)
        self.assertTrue(rowsAffected == 1)

        updatedUser = self.userDao.readId(user1.userId)
        self.assertTrue(user1.firstName == updatedUser.firstName)

        user1.firstName = "web"
        user1.lastName = "user"
        rowsAffected = self.userDao.update(user1)
        self.assertTrue(rowsAffected == 1)

    ##### RECORD #####
        

if __name__ == "__main__":
    unittest.main()