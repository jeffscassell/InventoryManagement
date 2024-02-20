from abc import ABC, abstractmethod
from user import User

class Database(ABC):
    """ Generic Database abstract base class. """

    ##### USERS #####

    @abstractmethod
    def createUser(self):
        """ Create a new user in the database. """

    @abstractmethod
    def readUser(self):
        """ Read a user from the database. """
    
    @abstractmethod
    def updateUser(self):
        """ Update a user in the database. """
    
    @abstractmethod
    def deleteUser(self):
        """ Delete a user from the database. """
    
    ##### INVENTORY #####
        
    @abstractmethod
    def createRecord(self):
        """ Create an inventory record in the database. """

    @abstractmethod
    def readRecord(self):
        """ Read an inventory record from the database. """

    @abstractmethod
    def updateRecord(self):
        """ Update an inventory record in the database. """
    
    @abstractmethod
    def deleteRecord(self):
        """ Delete an inventory record from the database. """