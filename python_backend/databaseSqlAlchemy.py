import datetime

from python_backend.abstractDatabase import Database
from python_backend.exceptions import DatabaseConnectionError, InvalidCredentialsError
from python_backend.types import ItemTypes



class SqlAlchemyDatabase(Database):
    
    def __getNewInventorySerial(self) -> str:
        ...
    
    
    def validateCredentials(self, email: str, password: str) -> bool:
        ...
        
    #======
    # Users
    #======
    
    def createUser(self, user: dict) -> None:
        ...
        
    
    def readUserByEmail(self, email: str) -> dict | None:
        ...
        
        
    def readUserById(self, id: int) -> dict | None:
        ...
        
        
    def readAllUsers(self) -> list[dict]:
        ...
        
        
    def modifyUserAdmin(self, id: int, state: bool) -> None:
        ...
        
        
    def modifyUserFreeze(self, id: int, state: bool) -> None:
        ...
        
    #==========
    # Inventory
    #==========
    
    def addItem(self, type: ItemTypes, item: dict) -> str:
        ...
        
        
    def readAuthors(self) -> list[str]:
        ...
        
        
    def readManufacturers(self) -> list[str]:
        ...
        
    def readEquipmentTypes(self) -> list[str]:
        ...
        
        
    def readDeviceTypes(self) -> list[str]:
        ...
        
        
    def readAddressTypes(self) -> list[str]:
        ...
        
        
    def readFeatures(self) -> list[str]:
        ...
        
        
    def readItem(self, inventorySerial: str) -> list[dict[str, None|bool|str|list[str|dict[str, str]]]]:
        ...
        
        
    def readAllItemsOfTypeById(self, type: ItemTypes, id: int) -> list[dict[str, None|bool|str|list[str|dict[str, str]]]]:
        ...
        
        
    def readAllItemGroupsByType(self, type: ItemTypes) -> list[dict[str, None|bool|str|list[str|dict[str, str]]]]:
        ...
        
    #========
    # Records
    #========
    
    def readRecord(self, id: int) -> dict[str, None|str|datetime.datetime|int]:
        ...
        
        
    def readOpenRecordsOfUser(self, id: int) -> list[dict[str, None|str|datetime.datetime|int]]:
        ...
        
        
    def readAllRecordsOfUser(self, id: int) -> list[dict[str, None|str|datetime.datetime|int]]:
        ...
        
        
    def readRecordsOverdueInNumDays(self, days: int = 0) -> list[dict[str, None|str|datetime.datetime|int]]:
        ...