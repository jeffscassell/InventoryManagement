from user import User
from dummy import Dummy
from abstracts import Database

class UserDao:
    database: Database

    def __init__(self, database: Database):
        self.database = database

    def canLogin(self, userId: str, userPassword: str) -> bool:
        return self.database.canLogin(userId, userPassword)

    def create(self, user: User) -> int:
        return self.database.create(user)

    def readId(self, userId: str) -> User:
        dummy = Dummy("users", "userId", userId)
        listOfRows = self.database.read(dummy)
        return User(*listOfRows[0])
    
    # def readAllUsers(self) -> list[User]:
    #     return self.database.readAllUsers()

    def update(self, user: User) -> int:
        return self.database.update(user)

    def delete(self, user: User) -> int:
        return self.database.delete(user)

    # def deleteMultiUser(self, listOfUsers: list[User]) -> None:
    #     self.database.deleteMultiUser(listOfUsers)
