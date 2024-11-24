from abc import ABC, abstractmethod
import datetime

from python_backend.labTypes import ItemTypes



class Database(ABC):
    """ Generic Database abstract base class. """

    # singleton pattern (there is only ever a SINGLE database instance)
    # TODO is this necessary? is it slowing down performance?
    # def __new__(cls):
    #     if not hasattr(cls, "instance"):
    #         cls.instance = super(Database, cls).__new__(cls)
    #     return cls.instance

    @abstractmethod
    def validateCredentials(self, email: str, password: str) -> bool:
        """
        Attempt to validate user credentials (email and password).
        
        :raises InvalidCredentialsError: If credentials are invalid.
        """
        ...

    @abstractmethod
    def __getNewInventorySerial(self) -> str:
        """
        Check the latest inventory serial and increment by 1, returning
        the value. For use in adding new items to inventory; a serial
        is needed to assign to the item.
        """

    ##### User #####

    @abstractmethod
    def addUser(self, user: dict) -> None: ...
    
    @abstractmethod
    def readUserById(self, id: int) -> dict | None: ...
    @abstractmethod
    def readUserByEmail(self, email: str) -> dict | None: ...
    @abstractmethod
    def readAllUsers(self) -> list[dict]: ...
    
    @abstractmethod
    def modifyUserFreeze(self, id: int, state: bool) -> None: ...
    @abstractmethod
    def modifyUserAdmin(self, id: int, state: bool) -> None: ...
    
    ##### Inventory #####
    
    @abstractmethod
    def addItem(self, type: ItemTypes, item: dict) -> str:
        """
        Add an item and return the item's inventory serial number.
        
        :param type: The type of item being added (book, device. etc.)
        :param item: A dictionary containing the properties of the item being added.
        :return str: Returns the newly-created inventory serial of the item.
        """
    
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
    def readItem(self, inventorySerial: str) -> list[dict[str, None|bool|str|list[str|dict[str, str]]]]:
        """
        Retrieve a single item from the database via its inventory serial with all
        data on the item.
        
        :param inventorySerial: The item's inventory serial.
        :return dict: Return the item in dictionary format.
        """
    @abstractmethod
    def readAllItemsOfTypeById(self, type: ItemTypes, id: int) -> list[dict[str, None|bool|str|list[str|dict[str, str]]]]:
        """
        Read all instances of an item from the database of matching item type and ID (e.g.,
        Book type with an ID of 1 will return all Books with the Book ID of 1).
        
        :param type: Item type (book, device, etc.).
        :param id: The ID of the item, specific to its type. (e.g., Book ID 1).
        :return list: Returns a list of all instances of a specific item.
        """
    @abstractmethod
    def readAllItemGroupsByType(self, type: ItemTypes) -> list[dict[str, None|bool|str|list[str|dict[str, str]]]]:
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
    

    ##### Record #####

    @abstractmethod
    def readRecord(self, id: int) -> dict[str, None|str|datetime.datetime|int]: ...
    @abstractmethod
    def readOpenRecordsOfUser(self, id: int) -> list[dict[str, None|str|datetime.datetime|int]]: ...
    @abstractmethod
    def readAllRecordsOfUser(self, id: int) -> list[dict[str, None|str|datetime.datetime|int]]: ...
    
    @abstractmethod
    def readRecordsOverdueInNumDays(self, days: int = 0) -> list[dict[str, None|str|datetime.datetime|int]]: ...