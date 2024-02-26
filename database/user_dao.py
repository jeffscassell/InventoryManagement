from database.user import User
from database.database import Database

class UserDao:
    database: Database

    def __init__(self, database: Database) -> None:
        self.database = database

    def canLogin(self, userId: str, userPassword: str) -> bool:
        self.database.canLogin(userId, userPassword)

    def readUserWithId(self, userId: str) -> User:
        return self.database.readUserWithId(userId)

    # def createUser(self, user: User) -> None:
    #     self.database.createUser(user)
    
    # def readAllUsers(self) -> list[User]:
    #     return self.database.readAllUsers()

    # def updateUser(self, user: User) -> None:
    #     self.database.updateUser(user)

    # def deleteUser(self, user: User) -> None:
    #     self.database.deleteUser(user)

    # def deleteMultiUser(self, listOfUsers: list[User]) -> None:
    #     self.database.deleteMultiUser(listOfUsers)
