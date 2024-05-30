from .abstract_database import Database
from .user import User
from .inventory_item_attributes import InventoryItemAttributes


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
    
    def readInventoryTypes(self) -> list[str]:
        return ["Book", "Device", "IO Cable", "Equipment"]
    
    def readInventoryTypeAttributes(inventoryType: str) -> dict[str, list]:
        match inventoryType:
            case "book":
                return {
                    "title": ["Title", 1, "inputField"],
                    "author": ["Author", 1, "inputField"],
                    "edition": ["Book Edition", 0, "inputField"],
                    "isbn": ["ISBN (10 or 13)", 1, "inputField"],
                    "publishYear": ["Publishing Year", 0, "inputField"],
                    "pageCount": ["Page Count", 0, "inputField"]
                }
            case "device":
                ...
            case "io_cable":
                ...
            case "equipment":
                ...
            case _:
                ...

    def createInventoryItem(inventoryAttributes: InventoryItemAttributes) -> None:
        ...
    
    def readUserAbc(userAbc: str) -> User: ...
    def readAllUsers() -> list[User]: ...
    def readCurrentRecordsOfUserAbc(): pass
    def readRecord(): pass
    def readRecordsOverdueInNumDays(): pass


class Book():
    properties: dict

    def getDisplayName(self):
        return self.properties["title"]