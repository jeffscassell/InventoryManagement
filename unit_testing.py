import unittest
from database.database_sql import MySqlDatabase
from database.user import User
from database.user_dao import UserDao
from database.record import Record
from database.record_dao import RecordDao

class MySqlDatabaseTestCase(unittest.TestCase):
    database = MySqlDatabase()
    user1 = User("abc123", "web", "user", 1, "testpassword", "abc123@utsa.edu", 2105551234)
    user2 = User("abc321", "web", "user", 0, "testpassword", "abc321@utsa.edu", 2105551234)

    # needs input sanitization
    def testCanLogin(self):
        self.assertTrue(self.database.canLogin("abc123", "test"))

    def testCreateUser(self):
        rowsAffected = self.database.createUser(self.user1)
        self.assertTrue(rowsAffected == 1)

    def testReadUserWithId(self):
        userRow = self.database.readUserWithId("abc123")
        self.assertTrue(userRow[0]["userId"] == "abc123")
        self.assertTrue(userRow[0]["firstName"] == "web")
        self.assertTrue(userRow[0]["lastName"] == "user")

    # should probably limit how many users we can read at a time
    # actually, do we really need these functions for handling multiple at once...?
    # def testReadMultiUserWithIds(self):
    #     listOfUserRows = self.database.readMultiUserWithIds(("abc123", "abc124"))
    #     self.assertTrue(len(listOfUserRows) == 2)
    #     self.assertTrue(listOfUserRows[0]["firstName"] == "web")
    #     self.assertTrue(listOfUserRows[1]["lastName"] == "user")

    # do we need this function?
    def testReadAllUsers(self):
        listOfUserRows = self.database.readAllUsers()
        self.assertTrue(len(listOfUserRows) > 1)
        self.assertTrue(listOfUserRows[0]["firstName"] == "web")
        self.assertTrue(listOfUserRows[1]["lastName"] == "user")

    def testUpdateUser(self):
        rowsAffected = self.database.updateUser(self.user1)
        self.assertTrue(rowsAffected == 1)

    def testDeleteUser(self):
        rowsAffected = self.database.deleteUser(self.user2)
        self.assertTrue(rowsAffected == 1)

    # should probably impose a limit here too
    # def testDeleteMultiUser(self):
    #     rowsAffected = self.database.deleteMultiUser(self.user1, self.user2)
    #     self.assertTrue(rowsAffected == 2)
        
    ##### RECORDS #####
    ###################
        
    def testCreateRecord(self):
        rowsAffected = self.database.createRecord(self.record)

    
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