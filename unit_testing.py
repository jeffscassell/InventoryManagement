import unittest
import mysql.connector
from database.database_sql import MySqlDatabase
from database.user import User
from database.user_dao import UserDao
from database.record import Record
from database.record_dao import RecordDao

class UserTestCase(unittest.TestCase):

    def testUserInstantiationNormal(self):
        userId = "abc123"
        firstName = "web"
        lastName = "user"
        isAdmin = 1
        userPassword = "test"
        email = "abc123@utsa.edu"
        phoneNumber = 2105551234
        user = User(userId, firstName, lastName, isAdmin, userPassword, email, phoneNumber)
        self.assertTrue(user.userId == "abc123")
        self.assertTrue(user.phoneNumber == 2105551234)

        # # incorrect number of arguments
        # self.assertRaises(Exception, User(userId))
    
    def testUserInstantiationWithDict(self):
        userDict = {
            "userId":"abc123",
            "firstName":"web",
            "lastName":"user",
            "isAdmin":1,
            "userPassword":"test",
            "email":"abc123@utsa.edu",
            "phoneNumber":2105551234
        }
        user = User(userDict)
        self.assertTrue(user.userId == "abc123")

        # incorrectUserDict = {
        #     "userId":"abc123",
        #     "firstName":"web",
        #     "lastName":"user",
        #     "isAdmin":1,
        #     "userPassword":"test",
        #     "email":"abc123@utsa.edu"
        # }
        # self.assertRaises(KeyError, User(incorrectUserDict))


class MySqlDatabaseTestCase(unittest.TestCase):
    database = MySqlDatabase()

    #############################
    ##### PRIVATE FUNCTIONS #####
    #############################

    # userDict = {
    #         "userId":"abc123",
    #         "firstName":"web",
    #         "lastName":"user",
    #         "isAdmin":1,
    #         "userPassword":"rowyourboat",
    #         "email":"abc123@utsa.edu",
    #         "phoneNumber":2105551234
    #     }
    # user = User(userDict)
    
    # def testGetColumnsStringOf(self):
    #     columnsString = self.database.getColumnsStringOf(self.user)
    #     self.assertTrue(columnsString == "userId, firstName, lastName, isAdmin, userPassword, email, phoneNumber")

    # def testGetValuesStringOf(self):
    #     valuesString = self.database.getValuesStringOf(self.user)
    #     self.assertTrue(valuesString == "%s, %s, %s, %s, %s, %s, %s")

    # def testGetValuesListOf(self):
    #     valuesList = self.database.getValuesListOf(self.user)
    #     self.assertTrue(valuesList == ["abc123", "web", "user", 1, "rowyourboat", "abc123@utsa.edu", 2105551234])

    ################
    ##### USER #####
    ################

    # exist in the database
    user1 = User("abc123", "web", "user", 1, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc123@utsa.edu", 2105551234)
    user2 = User("abc321", "web", "user", 0, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc321@utsa.edu", 2105551234)
    # does not exist in the database
    user3 = User("abc333", "web", "user", 0, "390cd92d0c6b96adecfe6d0027cde9af59de934a3274f4d8ecd13021d97c4bf7", "abc333@utsa.edu", 2105551234)

    # needs input sanitization
    def testCanLogin(self):
        self.assertTrue(self.database.canLogin("abc123", "test"))

    # def testCreateExistingUser(self):
    #     self.assertRaises(Exception, self.database.createUser, self.user1)

    def testCreateNewUser(self):
        rowsAffected = self.database.createUser(self.user3)
        self.assertTrue(rowsAffected == 1)

    def testReadUserWithId(self):
        userRow = self.database.readUserWithId("abc123")
        self.assertTrue(userRow[0]["userId"] == "abc123")
        self.assertTrue(userRow[0]["firstName"] == "web")
        self.assertTrue(userRow[0]["lastName"] == "user")

    def testReadAllUsers(self):
        listOfUserRows = self.database.readAllUsers()
        self.assertTrue(len(listOfUserRows) > 1)
        self.assertTrue(listOfUserRows[0]["firstName"] == "web")
        self.assertTrue(listOfUserRows[1]["lastName"] == "user")

    def testUpdateUser(self):
        rowsAffected = self.database.updateUser(self.user1)
        self.assertTrue(rowsAffected == 1)

    def testDeleteUser(self):
        rowsAffected = self.database.deleteUser(self.user3)
        self.assertTrue(rowsAffected == 1)

    # should probably limit how many users we can read at a time
    # actually, do we really need these functions for handling multiple at once...?
    # def testReadMultiUserWithIds(self):
    #     listOfUserRows = self.database.readMultiUserWithIds(("abc123", "abc124"))
    #     self.assertTrue(len(listOfUserRows) == 2)
    #     self.assertTrue(listOfUserRows[0]["firstName"] == "web")
    #     self.assertTrue(listOfUserRows[1]["lastName"] == "user")

    # should probably impose a limit here too
    # def testDeleteMultiUser(self):
    #     rowsAffected = self.database.deleteMultiUser(self.user1, self.user2)
    #     self.assertTrue(rowsAffected == 2)
    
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

    
# class UserDaoTestCase(unittest.TestCase):
#     database = MySqlDatabase()
#     userDao = UserDao(database)

#     def testCanLogin(self):
#         self.assertTrue(self.userDao.canLogin("abc123", "test"))
    
#     def testReadUserWithId(self):
#         user = self.userDao.readUserWithId("abc123")
#         self.assertIsInstance(user, User)
        

if __name__ == "__main__":
    unittest.main()