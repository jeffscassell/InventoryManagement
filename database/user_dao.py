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

    def addToDatabase(self, user: User) -> int:
        return self.database.create(user)

    def getUserFromId(self, userId: str) -> User:
        # Dummy object is used because the Database class requires DatabaseItem objects to act upon
        dummy = DatabaseItemDummy("users", "userId", userId)

        listOfRows = self.database.read(dummy)
        singleRow = listOfRows[0]
        return User(*singleRow)  # unpack the row's 7 elements
    
    def readAllInDatabase(self) -> list[User]:
        dummy = DatabaseItemDummy("users", "", "")
        listOfRows = self.database.readAll(dummy)
        listOfUsers: list[User] = []
        for row in listOfRows:
            listOfUsers.append(User(*row))
        
        return listOfUsers

    def updateInDatabase(self, user: User) -> int:
        return self.database.update(user)

    def deleteFromDatabase(self, user: User) -> int:
        return self.database.delete(user)

    # def deleteMultiUser(self, listOfUsers: list[User]) -> None:
    #     self.database.deleteMultiUser(listOfUsers)

    def buildUser(self,
            userId: str,
            firstName: str,
            lastName: str,
            isAdmin: int,
            userPassword: str,
            email: str,
            phoneNumber: int
        ) -> User:
        """ Builds and returns a User object using the supplied parameters. The user password is hashed
        during User object creation. """

        def hashPassword(password: str) -> str:
            # salt the password
            password += "SaltYourN00dles!"

            # convert password to byte string
            bytesPassword = password.encode()

            # hash the password
            return hashlib.sha256(bytesPassword).hexdigest()
        
        # perform sanitization/exception handling/etc
        userPassword = hashPassword(userPassword)

        return User(userId, firstName, lastName, isAdmin, userPassword, email, phoneNumber)
