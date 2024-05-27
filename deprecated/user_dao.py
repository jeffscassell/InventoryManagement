from ..database.user import User
from ..database.abstract_database import Database

import hashlib
from pandas import DataFrame

class UserDao:
    

    def isValidLogin(self, database: Database, userAbc: str, userPassword: str) -> bool:
        # hash the credentials
        userHash = self.__saltAndHashString(userAbc + userPassword)
        return database.isValidLogin(userAbc, userHash)


    def addNewUser(self, database: Database, user: User) -> int:
        return database.create(user)


    def getUserByAbc(self, database: Database, userAbc: str) -> User:
        #TODO sanitize input

        userDataFrame = database.readUserAbc(userAbc)
        return User(userDataFrame)  # unpack the list's elements
    

    def readAllUsers(self, database: Database) -> list[User]:
        listOfUserValueTuples = database.readAllUsers()
        listOfUsers: list[User] = []
        for userValueTuple in listOfUserValueTuples:
            listOfUsers.append(User(*userValueTuple))
        
        return listOfUsers


    def updateUser(self, database: Database, user: User) -> int:
        return database.update(user)


    def deleteUser(self, database: Database, user: User) -> int:
        return database.delete(user)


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