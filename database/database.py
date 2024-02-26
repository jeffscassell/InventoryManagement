from abc import ABC, abstractmethod
from database.user import User

# TODO: update this class after the functions that are actually needed are figured out (end of project)

class Database(ABC):
    """ Generic Database abstract base class. """

    # singleton pattern (there is only ever a SINGLE database instance)
    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super(Database, cls).__new__(cls)
        return cls.instance

    ##### USERS #####

    # @abstractmethod
    # def createUser(self, user: User) -> None:  ###### should functions return confirmations instead?
    #     """ Create a new user in the database. """
    # @abstractmethod
    # def readUserWithId(self, userId: str) -> User:
    #     """ Read a user from the database. """
    # @abstractmethod
    # def readAllUsers(self) -> list[User]:
    #     """ Read all users from the database, returning a list of the results. """
    # @abstractmethod
    # def updateUser(self, user: User) -> None:
    #     """ Update a user in the database. """
    # @abstractmethod
    # def deleteUser(self, user: User) -> None:
    #     """ Delete a user from the database. """
    # @abstractmethod
    # def deleteMultiUser(self, listOfUsers: list[User]) -> None:
    #     """ Delete multiple users from the database. """
    @abstractmethod
    def canLogin(self, userId: str, userPassword: str) -> bool:
        """ Attempt to login with user credentials (id and password), returning a bool for success/failure. """
    
    ##### INVENTORY #####
        
    ##### PICTURES #####
        
    ##### PROJECTS #####
        
    ##### LOCATIONS #####

    ##### RECORDS #####
        
    # @abstractmethod
    # def createRecord(self):
    #     """ Create an inventory record in the database. """
    # @abstractmethod
    # def readRecord(self):
    #     """ Read an inventory record from the database. """
    # @abstractmethod
    # def updateRecord(self):
    #     """ Update an inventory record in the database. """
    # @abstractmethod
    # def deleteRecord(self):
    #     """ Delete an inventory record from the database. """