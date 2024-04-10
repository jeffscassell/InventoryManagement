from .user import User
from .database_item_dummy import DatabaseItemDummy
from .abstracts import Database
import hashlib

class UserDao:
    database: Database

    def __init__(self, database: Database):
        self.database = database

    def canLogin(self, userId: str, userPassword: str) -> bool:
        return self.database.canLogin(userId, userPassword)

    def addNewUser(self, user: User) -> int:
        return self.database.create(user)

    def getUserFromId(self, userId: str) -> User:
        #TODO sanitize input

        listOfUserValues = self.database.readUserId(userId)
        return User(*listOfUserValues)  # unpack the list's elements
    
    def readAllInDatabase(self) -> list[User]:
        listOfUserValueTuples = self.database.readAllUsers()
        listOfUsers: list[User] = []
        for userValueTuple in listOfUserValueTuples:
            listOfUsers.append(User(*userValueTuple))
        
        return listOfUsers

    def updateUser(self, user: User) -> int:
        return self.database.update(user)

    def deleteUser(self, user: User) -> int:
        return self.database.delete(user)

    # def buildUser(self,
    #         userId: str,
    #         firstName: str,
    #         lastName: str,
    #         isAdmin: int,
    #         userPassword: str,
    #         email: str,
    #         phoneNumber: int
    #     ) -> User:
    #     """ Builds and returns a User object using the supplied parameters. The user password is hashed
    #     during User object creation. """

    #     def hashPassword(password: str) -> str:
    #         # salt the password
    #         password += "SaltYourN00dles!"

    #         # convert password to byte string
    #         bytesPassword = password.encode()

    #         # hash the password
    #         return hashlib.sha256(bytesPassword).hexdigest()
        
    #     # perform sanitization/exception handling/etc
    #     userPassword = hashPassword(userPassword)

    #     return User(userId, firstName, lastName, isAdmin, userPassword, email, phoneNumber)
