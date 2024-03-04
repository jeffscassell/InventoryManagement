from abc import ABC, abstractmethod
from database.user import User

# TODO: update this class after the functions that are actually needed are figured out (end of project)

class Database(ABC):
    """ Generic Database abstract base class. """

    # singleton pattern (there is only ever a SINGLE database instance)
    # TODO is this necessary? why? or is it slowing down performance?
    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super(Database, cls).__new__(cls)
        return cls.instance

    ##### USER #####

    @abstractmethod
    def canLogin(self, userId: str, userPassword: str) -> bool:
        """ Attempt to login with user credentials (ID and password), returning a bool for success/failure. """
    @abstractmethod
    def createUser(self, user: User) -> int:
        """ Create a new user in the database. """
    @abstractmethod
    def readUserWithId(self, userId: str) -> list[dict]:
        """ Read a user from the database with the user ID. """
    @abstractmethod
    def readAllUsers(self) -> list[dict]:
        """ Read all users from the database, returning a list of the results. """
    @abstractmethod
    def updateUser(self, user: User) -> int:
        """ Update a user in the database. """
    @abstractmethod
    def deleteUser(self, user: User) -> int:
        """ Delete a user from the database. """
    # @abstractmethod
    # def deleteMultiUser(self, listOfUsers: list[User]) -> None:
    #     """ Delete multiple users from the database. """

    ##### RECORD #####
        
    # @abstractmethod
    # def createRecord(self) -> int:
    #     """ Create an inventory record in the database. """
    # @abstractmethod
    # def readRecord(self):
    #     """ Read an inventory record from the database. """
    # @abstractmethod
    # def readAllRecords(self):
    #     pass
    # @abstractmethod
    # def updateRecord(self) -> int:
    #     """ Update an inventory record in the database. """
    # @abstractmethod
    # def deleteRecord(self) -> int:
    #     """ Delete an inventory record from the database. """
    
    # ##### INVENTORY #####
    
    # ##### DEVICE #####
        
    # @abstractmethod
    # def createDevice(self) -> int:
    #     pass
    # @abstractmethod
    # def readDeviceWithId(self):
    #     pass
    # @abstractmethod
    # def readAllDevices(self):
    #     pass
    # @abstractmethod
    # def updateDevice(self) -> int:
    #     pass
    # @abstractmethod
    # def deleteDevice(self) -> int:
    #     pass
        
    # ##### BOOK #####

    # @abstractmethod
    # def createBook(self) -> int:
    #     pass
    # @abstractmethod
    # def readBookWithId(self):
    #     pass
    # @abstractmethod
    # def readAllBooks(self):
    #     pass
    # @abstractmethod
    # def updateBook(self) -> int:
    #     pass
    # @abstractmethod
    # def deleteBook(self) -> int:
    #     pass
        
    # ##### IO_CABLE #####

    # @abstractmethod
    # def createIO_Cable(self) -> int:
    #     pass
    # @abstractmethod
    # def readIO_CableWithId(self):
    #     pass
    # @abstractmethod
    # def readAllIO_Cables(self):
    #     pass
    # @abstractmethod
    # def updateIO_Cable(self) -> int:
    #     pass
    # @abstractmethod
    # def deleteIO_Cable(self) -> int:
    #     pass
        
    # ##### EQUIPMENT #####

    # @abstractmethod
    # def createEquipment(self) -> int:
    #     pass
    # @abstractmethod
    # def readEquipmentWithId(self):
    #     pass
    # @abstractmethod
    # def readAllEquipment(self):
    #     pass
    # @abstractmethod
    # def updateEquipment(self) -> int:
    #     pass
    # @abstractmethod
    # def deleteEquipment(self) -> int:
    #     pass
        
    # ##### PICTURE #####

    # @abstractmethod
    # def createPicture(self) -> int:
    #     pass
    # @abstractmethod
    # def readPictureWithId(self):
    #     pass
    # @abstractmethod
    # def readAllPictures(self):
    #     pass
    # @abstractmethod
    # def updatePicture(self) -> int:
    #     pass
    # @abstractmethod
    # def deletePicture(self) -> int:
    #     pass
        
    # ##### PROJECT #####

    # @abstractmethod
    # def createProject(self) -> int:
    #     pass
    # @abstractmethod
    # def readProjectWithId(self):
    #     pass
    # @abstractmethod
    # def readAllProjects(self):
    #     pass
    # @abstractmethod
    # def updateProject(self) -> int:
    #     pass
    # @abstractmethod
    # def deleteProject(self) -> int:
    #     pass
        
    # ##### LOCATION #####

    # @abstractmethod
    # def createLocation(self) -> int:
    #     pass
    # @abstractmethod
    # def readLocationWithId(self):
    #     pass
    # @abstractmethod
    # def readAllLocations(self):
    #     pass
    # @abstractmethod
    # def updateLocation(self) -> int:
    #     pass
    # @abstractmethod
    # def deleteLocation(self) -> int:
    #     pass