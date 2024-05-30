from .abstract_database import Database
from .user import User


class MockDatabase(Database):
    
    def isConnected(self):
        return True
    
    def isValidLogin(self, userAbc, password):
        if len(userAbc) == 6 and password:
            return True
        else:
            return False
        
    def getNewInventorySerial() -> str:
        return "ICF1000"
    
    def readUserAbc(userAbc: str) -> User: ...
    def readAllUsers() -> list[User]: ...
    def readCurrentRecordsOfUserAbc(): pass
    def readRecord(): pass
    def readRecordsOverdueInNumDays(): pass

    