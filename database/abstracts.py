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
    def canLogin(self, userId: str, userPassword: str) -> bool:
        """ Attempt to login with user credentials (ID and password), returning a bool for success/failure. """

    @abstractmethod
    def create() -> int: pass
    @abstractmethod
    def createWithoutId() -> int: pass

    # @abstractmethod
    # def read(): pass
    # @abstractmethod
    # def readAll(): pass

    ##### USER #####

    @abstractmethod
    def readUserId(userId: str) -> tuple: pass
    @abstractmethod
    def readAllUsers() -> list[tuple]: pass

    ##### RECORD #####

    @abstractmethod
    def readRecord(recordId: int) -> tuple: pass
    @abstractmethod
    def readCurrentRecordsOfUserId(userId: str) -> list[tuple]: pass
    @abstractmethod
    def readRecordsOverdueInNumDays(numberOfDays: int) -> list[tuple]: pass

    @abstractmethod
    def update() -> int: pass
    @abstractmethod
    def delete() -> int: pass
