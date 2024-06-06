from database.inventory_item import InventoryItem
from .abstract_database import Database
from .user import User
from .inventory_item_attributes import InventoryItemAttributes
from .inventory_item import InventoryItem


class MockDatabase(Database):

    authors: list[str] = ["Dan Abnett", "OccupyTheWeb", "Glen Cook", "Brandon Sanderson"]
    
    def isConnected(self):
        return True
    
    def isValidLogin(self, userAbc, password):
        if len(userAbc) == 6 and password:
            return True
        else:
            return False
        
    def getNewInventorySerial() -> str:
        return "ICF1000"

    def readInventoryItem(self, inventorySerial: str) -> InventoryItem: ...
    
    def readInventoryItem(inventorySerial: str) -> InventoryItem: ...

    def readInventoryTypes(self) -> dict[str, str]:
        return {"BOOK": "Book", "DEVICE": "Device", "IO_CABLE": "IO Cable", "EQUIPMENT": "Equipment"}
    
    def readAdminNavigationOptions(self) -> list[dict]:
        return [
            {"isActive": "active", "displayName": "Add Inventory"},
            {"isActive": "", "displayName": "Check-in Inventory"},
            {"isActive": "", "displayName": "Edit Inventory"},
            {"isActive": "", "displayName": "Delete Inventory"},
            {"isActive": "", "displayName": "Retire Inventory"},
            {"isActive": "", "displayName": "Manage Inventory"}
        ]
        
        
    def readInventoryTypeAttributes(self, inventoryType: str) -> dict[str, dict]:
        match inventoryType:
            case "BOOK":
                return {
                    "title": {"displayName": "Title", "isRequired": 1, "formType": "inputField", "formTypeSubData" : "text"},
                    "author": {"displayName": "Author", "isRequired": 1, "formType": "dropdown", "formTypeSubData" : self.authors},
                    "edition": {"displayName": "Book Edition", "isRequired": 0, "formType": "inputField", "formTypeSubData" : "text"},
                    "isbn": {"displayName": "ISBN (10 or 13)", "isRequired": 1, "formType": "inputField", "formTypeSubData" : "number" },
                    "publishYear": {"displayName": "Publishing Year", "isRequired": 0, "formType": "inputField", "formTypeSubData" : "text"},
                    "pageCount": {"displayName": "Page Count", "isRequired": 0, "formType": "inputField", "formTypeSubData" : "number"}
                }
            case "DEVICE":
                ...
            case "IO_CABLE":
                ...
            case "EQUIPMENT":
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

    def getDisplayKey(self):
        return "title"