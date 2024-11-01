from abc import ABC, abstractmethod

from user import User
from inventoryItem import InventoryItem


class Database(ABC):
    """ Generic Database abstract base class. """

    # singleton pattern (there is only ever a SINGLE database instance)
    # TODO is this necessary? is it slowing down performance?
    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super(Database, cls).__new__(cls)
        return cls.instance

    @abstractmethod
    def isConnected() -> bool: ...
    @abstractmethod
    def isValidLogin(self, userAbc: str, userHash: str) -> bool:
        """
        Attempt to login with user credentials (abc123 and user hash), returning a bool for success/failure.
        """
    # @abstractmethod
    # def isValidDeviceType(property: str) -> bool: ...
    # @abstractmethod
    # def isValidIO_CableType(property: str) -> bool: ...
    # @abstractmethod
    # def isValidManufacturer(property: str) -> bool: ...

    @abstractmethod
    def getNewInventorySerial() -> str: ...
    @abstractmethod
    def readInventoryTypes() -> list[str]: ...
    @abstractmethod
    def readInventoryTypeAttributes(self, inventoryType: str) -> dict[str, list]: ...
    @abstractmethod
    def readInventoryItem(self, inventorySerial: str) -> InventoryItem: ...

    # @abstractmethod
    # def create() -> int: ...
    # @abstractmethod
    # def createWithoutId() -> int: ...
    # @abstractmethod
    # def update() -> int: ...
    # @abstractmethod
    # def delete() -> int: ...

    ##### USER #####

    @abstractmethod
    def readUserAbc(self, userAbc: str) -> User: ...
    @abstractmethod
    def readAllUsers() -> list[User]: ...

    ##### RECORD #####

    @abstractmethod
    def readRecord(self, recordId: int) -> tuple: ...
    @abstractmethod
    def readCurrentRecordsOfUserAbc(self, userAbc: str) -> list[tuple]: ...
    @abstractmethod
    def readRecordsOverdueInNumDays(self, numberOfDays: int) -> list[tuple]: ...