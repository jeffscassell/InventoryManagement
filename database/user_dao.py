from database.user import User
from database.database import Database

class UserDao:
    database: Database

    def __init__(self, database: Database):
        self.database = database

    def canLogin(self, userId: str, userPassword: str) -> bool:
        return self.database.canLogin(userId, userPassword)

    def createUser(self, user: User) -> int:
        return self.database.createUser(user)

    def readUserWithId(self, userId: str) -> User:
        listOfRows = self.database.readUserWithId(userId)
        return User(listOfRows)
    
    # def readAllUsers(self) -> list[User]:
    #     return self.database.readAllUsers()

    def updateUser(self, user: User) -> int:
        return self.database.updateUser(user)

    def deleteUser(self, user: User) -> int:
        return self.database.deleteUser(user)

    # def deleteMultiUser(self, listOfUsers: list[User]) -> None:
    #     self.database.deleteMultiUser(listOfUsers)
