from .user import User
from .database_item_dummy import DatabaseItemDummy
from .abstracts import Database

import hashlib
from pandas import DataFrame

class UserDao:
    database: Database

    def __init__(self, database: Database):
        self.database = database

    def canLogin(self, userAbc: str, userPassword: str) -> bool:
        # hash the credentials
        userHash = self.__saltAndHashString(userAbc + userPassword)
        return self.database.canLogin(userAbc, userHash)

    def addNewUser(self, user: User) -> int:
        return self.database.create(user)

    def getUserByAbc(self, userAbc: str) -> User:
        #TODO sanitize input

        userDataFrame = self.database.readUserAbc(userAbc)
        return User(userDataFrame)  # unpack the list's elements
    
    def readAllUsers(self) -> list[User]:
        listOfUserValueTuples = self.database.readAllUsers()
        listOfUsers: list[User] = []
        for userValueTuple in listOfUserValueTuples:
            listOfUsers.append(User(*userValueTuple))
        
        return listOfUsers

    def updateUser(self, user: User) -> int:
        return self.database.update(user)

    def deleteUser(self, user: User) -> int:
        return self.database.delete(user)

    def buildUser(self,
            userAbc: str,
            firstName: str,
            lastName: str,
            isAdmin: int,
            userPassword: str,
            email: str,
            phoneNumber: int
        ) -> User:
        """ Builds and returns a User object using the supplied parameters. The user password is hashed
        during User object creation. """
        
        #TODO perform sanitization/exception handling/etc
        userHash = self.__saltAndHashString(userAbc + userPassword)

        return User(userAbc, firstName, lastName, isAdmin, userHash, email, phoneNumber)

    def __saltAndHashString(self, string: str) -> str:
        # (too complicated for this project, but more secure) pull salt from the database
        # sessionId = salt + microTime
        
        # salt the text
        string += "SaltYourN00dles!"

        # convert normal string to byte string
        bytesString = string.encode()

        # return the hashed text
        return hashlib.sha256(bytesString).hexdigest()