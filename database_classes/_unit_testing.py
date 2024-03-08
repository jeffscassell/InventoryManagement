import unittest
from database_sql import MySqlDatabase
from dummy import Dummy
from user_dao import UserDao, User
from record_dao import RecordDao, Record
import datetime

# exist in the database
user1 = User("abc123", "web", "user", 1, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc123@utsa.edu", 2105551234)
user2 = User("abc321", "web", "user", 0, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc321@utsa.edu", 2105551234)
# does not exist in the database
user3 = User("abc333", "web", "user", 0, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc333@utsa.edu", 2105551234)

class UserTestCase(unittest.TestCase):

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
        self.assertTrue(user.userId == "abc123")
        self.assertTrue(user.phoneNumber == 2105551234)
        self.assertTrue(user.sqlProperties.primaryKey == "abc123")

        # # incorrect number of arguments
        # self.assertRaises(Exception, User(userId))


class RecordTestCase(unittest.TestCase):

    def testRecordInstantiation(self):
        recordId = 1
        dateCheckedOut = datetime.datetime.now()
        dateCheckedIn = datetime.datetime.now()
        inventorySerial = "000005aaa"
        userId = "abc123"

        record = Record(recordId, dateCheckedOut, dateCheckedIn, inventorySerial, userId)
        self.assertTrue(record.recordId == 1)
        self.assertTrue(record.sqlProperties.primaryKey == 1)


class DeviceTestCase(unittest.TestCase):

    def testDeviceInstantiation(self):
        pass


class MySqlDatabaseTestCase(unittest.TestCase):
    database = MySqlDatabase()

    ################
    ##### USER #####
    ################

    # # exist in the database
    # user1 = User("abc123", "web", "user", 1, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc123@utsa.edu", 2105551234)
    # user2 = User("abc321", "web", "user", 0, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc321@utsa.edu", 2105551234)
    # # does not exist in the database
    # user3 = User("abc333", "web", "user", 0, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc333@utsa.edu", 2105551234)

    # # needs input sanitization
    # def testCanLogin(self):
    #     self.assertTrue(self.database.canLogin("abc123", "test"))
    #     self.assertFalse(self.database.canLogin("abc123", "wrongpassword"))

    # # def testCreateExistingUser(self):
    # #     self.assertRaises(Exception, self.database.create, self.user1)

    # def testCreateUpdateDeleteUser(self):
    #     # create
    #     rowsAffected = self.database.create(self.user3)
    #     self.assertTrue(rowsAffected == 1)

    #     # update
    #     self.user3.firstName = "bob"
    #     rowsAffected = self.database.update(self.user3)
    #     self.assertTrue(rowsAffected == 1)
    #     newUser = User(*self.database.read(self.user3)[0])  # * unpacks the list into its individual variables
    #     self.assertTrue(newUser.firstName == self.user3.firstName)

    #     # delete
    #     rowsAffected = self.database.delete(self.user3)
    #     self.assertTrue(rowsAffected == 1)

    # def testReadUser(self):
    #     dummy = Dummy("users", "userId", "abc123")
    #     userList = self.database.read(dummy)
    #     self.assertTrue(userList[0][0] == "abc123")  # row 1, column 1
    #     self.assertTrue(userList[0][1] == "web")  # row 1, column 2
    #     self.assertTrue(userList[0][2] == "user")

    # def testReadAllUsers(self):
    #     dummy = Dummy("users", "", "")
    #     listOfUserRows = self.database.readAll(dummy)
    #     self.assertTrue(len(listOfUserRows) > 1)
    #     self.assertTrue(listOfUserRows[0][1] == "web")
    #     self.assertTrue(listOfUserRows[1][2] == "user")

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
        
    # def testCreateRecord(self):
    #     rowsAffected = self.database.createRecord(self.record)
    #     self.assertTrue(rowsAffected == 1)

    # def testReadRecordWithId(self):
    #     listOfRecords = self.database.readRecordWithId(1)
    #     self.assertIsInstance(listOfRecords, list[dict])
    
    # def testReadAllRecords(self):
    #     listOfRecords = self.database.readAllRecords()

    
class UserDaoTestCase(unittest.TestCase):
    database = MySqlDatabase()
    userDao = UserDao(database)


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
        

if __name__ == "__main__":
    unittest.main()