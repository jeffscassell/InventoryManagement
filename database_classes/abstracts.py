from abc import ABC, abstractmethod
from mysql_properties_interface import MySqlProperties

class DatabaseItem:
    sqlProperties: MySqlProperties

    def __init__(self, properties: MySqlProperties):
        self.sqlProperties = properties

    @abstractmethod
    def updateProperties():
        pass

class Database(ABC):
    """ Generic Database abstract base class. """

    # singleton pattern (there is only ever a SINGLE database instance)
    # TODO is this necessary? why? or is it slowing down performance?
    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super(Database, cls).__new__(cls)
        return cls.instance

    @abstractmethod
    def canLogin(self, userId: str, userPassword: str) -> bool:
        """ Attempt to login with user credentials (ID and password), returning a bool for success/failure. """
    @abstractmethod
    def create() -> int:
        pass
    @abstractmethod
    def read():
        pass
    @abstractmethod
    def readAll():
        pass
    @abstractmethod
    def update() -> int:
        pass
    @abstractmethod
    def delete() -> int:
        pass
