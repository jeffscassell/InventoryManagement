from abc import ABC, abstractmethod
import datetime
from flask import Flask



class Database(ABC):
    """ Generic Database abstract base class. """

    # singleton pattern (there is only ever a SINGLE database instance)
    # def __new__(cls):
    #     if not hasattr(cls, "instance"):
    #         cls.instance = super(Database, cls).__new__(cls)
    #     return cls.instance

    @abstractmethod
    def _getNewInventorySerial(self) -> str:
        """
        Check the latest inventory serial and increment by 1, returning
        the value. For use in adding new items to inventory.
        
        If there are no entries yet, it returns the starting serial of
        "ICF-10000".
        """
    
    @abstractmethod
    def initialize(self, app: Flask) -> None:
        """ Perform any necessary setup on the database. """
    
    @abstractmethod
    def addSampleSeeds(self, app: Flask) -> None:
        """ Seed the database with sample data. """

    #=====
    # User
    #=====

    @abstractmethod
    def attemptLogin(self, email: str, password: str) -> dict:
        """
        Attempt to validate user credentials (email and password) and login.
        
        :raises InvalidCredentialsError: If credentials are invalid.
        """

    @abstractmethod
    def addUser(self, properties: dict) -> None: ...
    
    @abstractmethod
    def readUserById(self, id: int) -> dict: ...
    """
    Read a User based on their ID.
    
    :raises NotFoundError: If the user ID does not exist in the database.
    """
    
    # @abstractmethod
    # def readUserByEmail(self, email: str) -> dict: ...
    
    @abstractmethod
    def readAllUsers(self) -> list[dict] | None: ...
    
    @abstractmethod
    def updateUserFreeze(self, id: int, state: bool) -> None: ...
    @abstractmethod
    def updateUserAdmin(self, id: int, state: bool) -> None: ...
    
    #==========
    # Inventory
    #==========
    
    @abstractmethod
    def addNewItems(self, itemType: str, quantity: int, properties: dict) -> list[str]:
        """
        Add new items and return the items' inventory serial numbers.
        
        :param itemType: The type of item being added (book, device. etc.)
        :param quantity: The number of item instances being added.
        :param itemProperties: A dictionary containing the properties of the item being added.
        :return list[str]: Returns the newly-created inventory serials of the items.
        """
        
    @abstractmethod
    def addExistingItems(self, itemType: str, id: int, quantity: int) -> list[str]:
        """
        Add additional instances of an item that already exists and return
        the new inventory serial numbers.
        """
    
    @abstractmethod
    def deleteItem(self, serial: str) -> None:
        """ Delete a single instance of an item. """
    
    @abstractmethod
    def deleteAllItem(self, itemType: str, id: int) -> None:
        """ Delete all instances of an item. """
    
    @abstractmethod
    def readItem(self, inventorySerial: str) -> dict[str, None|bool|str|list[str|dict[str, str]]]:
        """
        Retrieve a single item from the database via its inventory serial with all
        data on the item.
        
        :param inventorySerial: The item's inventory serial.
        :return dict: Return the item in dictionary format.
        """
        
    @abstractmethod
    def readAllItemsOfTypeById(self, itemType: str, id: int) -> list[dict[str, None|bool|str|list[str|dict[str, str]]]]:
        """
        Read all instances of an item from the database of matching item type and ID (e.g.,
        Book type with an ID of 1 will return all Books with the Book ID of 1).
        
        :param itemType: Item type (book, device, etc.).
        :param id: The ID of the item, specific to its type. (e.g., Book ID 1).
        :return list: Returns a list of all instances of a specific item.
        """
        
    @abstractmethod
    def readAllItemGroupsByType(self, itemType: str) -> list[dict[str, None|bool|str|list[str|dict[str, str]]]]:
        """
        This is the call to make for a high-level overview of the inventory.
        
        Read all the "item groups" of an item type. Does not contain all available
        data for items, but most, and includes metadata such as how many of the
        items exist in inventory compared to how many are available to check out.
        
        For example, read all Books, returning the "groups" of items,
        rather than the individual items themselves. 3 of Books matching ID 0,
        1 Book matching ID 1, 3 Books matching ID 2, ...
        
        :return Item Groups: The metadata of all the items of an item type, including how many there exist in inventory compared to how many are
        available, and all of the inventory serials within that group. Still contains most relevant other data to that item.
        """
    
    #=======
    # Record
    #=======
    @abstractmethod
    def checkOut(self, inventorySerial: str, userId: int) -> None: ...
    @abstractmethod
    def checkIn(self, inventorySerial: str) -> None: ...
    @abstractmethod
    def readRecord(self, id: int) -> dict[str, None|str|datetime.datetime|int]: ...
    @abstractmethod
    def readOpenRecordsOfUser(self, id: int) -> list[dict[str, None|str|datetime.datetime|int]]: ...
    @abstractmethod
    def readAllRecordsOfUser(self, id: int) -> list[dict[str, None|str|datetime.datetime|int]]: ...
    
    @abstractmethod
    def readRecordsOverdueInNumDays(self, days: int = 0) -> list[dict[str, None|str|datetime.datetime|int]]: ...
    
    #=====
    # Misc
    #=====
    
    @abstractmethod
    def readAuthors(self) -> list[str]: ...
    @abstractmethod
    def readManufacturers(self) -> list[str]: ...
    @abstractmethod
    def readEquipmentTypes(self) -> list[str]: ...
    @abstractmethod
    def readDeviceTypes(self) -> list[str]: ...
    @abstractmethod
    def readAddressTypes(self) -> list[str]: ...
    @abstractmethod
    def readFeatures(self) -> list[str]: ...
    @abstractmethod
    def readCableTypes(self) -> list[str]: ...
    @abstractmethod
    def readUsbConnectors(self) -> list[str]: ...