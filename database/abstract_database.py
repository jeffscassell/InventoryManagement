from abc import ABC, abstractmethod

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
    def __getNewInventorySerial() -> str: pass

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

    @abstractmethod
    def readRecord(recordId: int) -> tuple: pass
    @abstractmethod
    def readCurrentRecordsOfUserAbc(userAbc: str) -> list[tuple]: pass
    @abstractmethod
    def readRecordsOverdueInNumDays(numberOfDays: int) -> list[tuple]: pass