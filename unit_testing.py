import unittest
from database.database_sql import MySqlDatabase
from database.user_dao import UserDao
from database.user import User

class MySqlDatabaseTestCase(unittest.TestCase):
    database = MySqlDatabase()

    def testCanLogin(self):
        self.assertTrue(self.database.canLogin("abc123", "test"))

    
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