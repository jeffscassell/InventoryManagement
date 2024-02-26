from user import User
from database import Database

class UserDao:
    database: Database

    def __init__(self, database: Database) -> None:
        self.database = database

    def createUser(self, user: User) -> None:
        self.database.createUser(user)

    def readUserWithId(self, userId: str) -> User:
        return self.database.readUserWithId(userId)
    
    def readAllUsers(self) -> list[User]:
        return self.database.readAllUsers()

    def updateUser(self, user: User) -> None:
        self.database.updateUser(user)

    def deleteUser(self, user: User) -> None:
        self.database.deleteUser(user)

    def deleteMultiUser(self, listOfUsers: list[User]) -> None:
        self.database.deleteMultiUser(listOfUsers)

    def login(self, userId: str, userPassword: str) -> bool:
        self.database.login(userId, userPassword)
