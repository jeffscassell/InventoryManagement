from inventoryItem import InventoryItem
# from .abstract_database import Database
from user import User
from inventoryItemAttributes import InventoryItemAttributes
from inventoryItem import InventoryItem



class MockDatabase():

    authors: list[str] = ["Dan Abnett", "OccupyTheWeb", "Glen Cook", "Brandon Sanderson"]
    
    def isConnected(self):
        return True
    
    def isValidLogin(self, email, password):
        if (email == "tyler.durden@utsa.edu" & password == "abc123"):
            return True
        if (email == "john.smith@utsa.edu" & password == "password"):
            return True
        
        return False
        
    def getNewInventorySerial(self) -> str:
        return "ICF-1000"

    def readBook(self, inventorySerial: str) -> InventoryItem: ...
    def readDevice(self, inventorySerial: str) -> InventoryItem: ...
    def readEquipment(self, inventorySerial: str) -> InventoryItem: ...
    def readCable(self, inventorySerial: str) -> InventoryItem: ...

    def createInventoryItem(self, inventoryAttributes: InventoryItemAttributes) -> None:
        ...
    
    def readUserByEmail(self, email: str) -> User:
        if (email == "tyler.durden@utsa.edu"):
            return User (
                id = "0",
                firstName = "Tyler",
                lastName = "Durden",
                email = "tyler.durden@utsa.edu",
                phone = "(210) 555-1234",
                isAdmin = True,
                isFrozen = False
            )
        if (email == "john.smith@utsa.edu"):
            return User (
                id = "1",
                firstName = "John",
                lastName = "Smith",
                email = "john.smith@utsa.edu",
                phone = "(210) 555-4321",
                isAdmin = False,
                isFrozen = False
            )
        
        #? handle differently in real module
        raise Exception("User email could not be found")

    def readAllUsers(self) -> list[User]: ...
    def readCurrentRecordsOfUser(self, email: str): pass
    def readRecord(self, id: str): pass
    def readRecordsOverdueInNumDays(self): pass


class Book():
    properties: dict

    def getDisplayKey(self):
        return "title"