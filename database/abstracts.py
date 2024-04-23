from abc import ABC, abstractmethod

from .database_mysql_interface import MySqlDatabaseInterface


class DatabaseItem(ABC):
    # coupled to MySql for type checking, change in the future to whatever the database is using
    # (if anything)
    sqlInterface: MySqlDatabaseInterface

    def __init__(self, sqlInterface: MySqlDatabaseInterface):
        self.sqlInterface = sqlInterface

    # for MySqlDatabase
    @abstractmethod
    def updateSqlInterface():
        """ Manually creates the MySqlProperties object when run, thus "updating" it. """


class InventoryItem(DatabaseItem, ABC):
    """ An abstract base class for inventory objects. """


    inventorySerial: str
    inventoryName: str
    isBroken: bool
    # TODO add picture, location


    def __init__(
            self,
            inventorySerial: int,
            inventoryName: str,
            isBroken: bool,
            sqlInterface: MySqlDatabaseInterface
        ):

        self.inventorySerial = inventorySerial
        self.inventoryName = inventoryName
        self.isBroken = isBroken

        super().__init__(sqlInterface)
        

    def updateSqlInterface(): pass


class Database(ABC):
    """ Generic Database abstract base class. """

    # singleton pattern (there is only ever a SINGLE database instance)
    # TODO is this necessary? is it slowing down performance?
    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super(Database, cls).__new__(cls)
        return cls.instance

    @abstractmethod
    def isConnected() -> bool: pass
    @abstractmethod
    def isValidLogin(self, userAbc: str, userHash: str) -> bool:
        """
        Attempt to login with user credentials (abc123 and user hash), returning a bool for success/failure.
        """
    @abstractmethod
    def getNewInventorySerial() -> str: pass

    @abstractmethod
    def create() -> int: pass
    @abstractmethod
    def createWithoutId() -> int: pass
    @abstractmethod
    def update() -> int: pass
    @abstractmethod
    def delete() -> int: pass

    ##### USER #####

    @abstractmethod
    def readUserAbc(userAbc: str) -> tuple: pass
    @abstractmethod
    def readAllUsers() -> list[tuple]: pass

    ##### RECORD #####

    # @abstractmethod
    # def readRecord(recordId: int) -> tuple: pass
    # @abstractmethod
    # def readCurrentRecordsOfUserAbc(userAbc: str) -> list[tuple]: pass
    # @abstractmethod
    # def readRecordsOverdueInNumDays(numberOfDays: int) -> list[tuple]: pass


class InventoryItemDao(ABC):

    @abstractmethod
    def getInventoryItem(self, database: Database, inventorySerial: str): pass
    @abstractmethod
    def delete(self, database: Database, inventoryItem: InventoryItem): pass
