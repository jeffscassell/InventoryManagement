from inventoryItem import InventoryItem
# from .abstract_database import Database
from user import User
from inventoryItemAttributes import ItemAttributes
from inventoryItem import InventoryItem
from exceptions import InvalidLoginError, EntryAlreadyExistsError
from labTypes import ItemTypes



class MockDatabase():

    authors: list[str] = ["Dan Abnett", "OccupyTheWeb", "Glen Cook", "Brandon Sanderson"]
    
    def isValidLogin(self, email, password):
        if (email == "tyler.durden@utsa.edu" and password == "abc123"):
            return True
        if (email == "john.smith@utsa.edu" and password == "password"):
            return True
        
        raise InvalidLoginError
    
    def getNewInventorySerial(self) -> str:
        return "ICF-1000"
    
    def createUser(self, email: str, firstName: str, lastName: str, hashedPassword: str, phone: str = "") -> None:
        if (email == "tyler.durden@utsa.edu" or email == "john.smith@utsa.edu"):
            raise EntryAlreadyExistsError
        return
        
    def createBook(self, title: str, authors: list[str], quantity: int, isbn: str, edition: str = "", year: str = "", pageCount: str = "") -> None:
        return

    def readBook(self, inventorySerial: str) -> InventoryItem: ...
    def readDevice(self, inventorySerial: str) -> InventoryItem: ...
    def readEquipment(self, inventorySerial: str) -> InventoryItem: ...
    def readCable(self, inventorySerial: str) -> InventoryItem: ...

    def createInventoryItem(self, inventoryAttributes: ItemAttributes) -> None:
        ...
        
    def readAllItemGroups(self) -> list[dict]:
        ...
        
    bookGroups = [
        {
            "bookId": "0",
            "title": "Linux Basics for Hackers",
            "authors": ["OccupyTheWeb"],
            "isbn": "9781593278557",
            "year": "2019",
            "pageCount": "211",
            "edition": "1st",
            "numAvailable": "1",
            "numTotal": "3",
            "inventorySerials": ["ICF-00001", "ICF-00002", "ICF-00003"]
        }, {
            "bookId": "1",
            "title": "Hacking APIs",
            "authors": ["Corey Ball"],
            "isbn": "9781718502444",
            "year": "2022",
            "pageCount": "333",
            "edition": "1st",
            "numAvailable": "0",
            "numTotal": "1",
            "inventorySerials": ["ICF-00012"]
        }, {
            "bookId": "2",
            "title": "C Programming Language",
            "authors": ["Brian Kernighan", "Dennis Ritchie"],
            "isbn": "9780131103627",
            "year": "1988",
            "pageCount": "279",
            "edition": "2nd",
            "numAvailable": "1",
            "numTotal": "1",
            "inventorySerials": ["ICF-00013"]
        }
    ]
        
    def readAllItemsById(self, type: str, id: int) -> list[dict]:
        match type:
            case ItemTypes.BOOK:
                return [
                    {
                        "itemId": "0",
                        "bookId": "0",
                        "inventorySerial": "ICF-00001",
                        "title": "Linux Basics for Hackers",
                        "authors": ["OccupyTheWeb"],
                        "isbn": "9781593278557",
                        "year": "2019",
                        "pageCount": "211",
                        "edition": "1st",
                        "isAvailable": True,
                        "currentHolder": None
                    }, {
                        "itemId": "1",
                        "bookId": "0",
                        "inventorySerial": "ICF-00002",
                        "title": "Linux Basics for Hackers",
                        "authors": ["OccupyTheWeb"],
                        "isbn": "9781593278557",
                        "year": "2019",
                        "pageCount": "211",
                        "edition": "1st",
                        "isAvailable": False,
                        "currentHolder": "Tyler Durden"
                    }, {
                        "itemId": "2",
                        "bookId": "0",
                        "inventorySerial": "ICF-00003",
                        "title": "Linux Basics for Hackers",
                        "authors": ["OccupyTheWeb"],
                        "isbn": "9781593278557",
                        "year": "2019",
                        "pageCount": "211",
                        "edition": "1st",
                        "isAvailable": False,
                        "currentHolder": "Margot Robbie"
                    }
                ]
            case ItemTypes.DEVICE:
                return [
                    {
                        "itemId": "5",
                        "deviceId": "0",
                        "inventorySerial": "ICF-00006",
                        "name": "YI 1080p Home Camera",
                        "manufacturer": "YI",
                        "type": "Camera",
                        "features": ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
                        "model": "1080p Home Camera",
                        "version": None,
                        "addresses": None,
                        "isAvailable": True,
                        "currentHolder": None
                    }, {
                        "itemId": "6",
                        "deviceId": "0",
                        "inventorySerial": "ICF-00007",
                        "name": "YI 1080p Home Camera",
                        "manufacturer": "YI",
                        "type": "Camera",
                        "features": ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
                        "model": "1080p Home Camera",
                        "version": None,
                        "addresses": None,
                        "isAvailable": True,
                        "currentHolder": None
                    }, {
                        "itemId": "7",
                        "deviceId": "0",
                        "inventorySerial": "ICF-00008",
                        "name": "YI 1080p Home Camera",
                        "manufacturer": "YI",
                        "type": "Camera",
                        "features": ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
                        "model": "1080p Home Camera",
                        "version": None,
                        "addresses": None,
                        "isAvailable": False,
                        "currentHolder": "John Smith"
                    }
                ]
            case ItemTypes.EQUIPMENT:
                return [
                    {
                        "itemId": "3",
                        "equipmentId": "1",
                        "inventorySerial": "ICF-00004",
                        "name": "ALFA USB Wi-Fi 802.11ax Network Adapter",
                        "manufacturer": "ALFA",
                        "features": ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
                        "type": "Network Card",
                        "isAvailable": True,
                        "currentHolder": None
                    }, {
                        "itemId": "4",
                        "equipmentId": "1",
                        "inventorySerial": "ICF-00005",
                        "name": "ALFA USB Wi-Fi 802.11ax Network Adapter",
                        "manufacturer": "ALFA",
                        "features": ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
                        "type": "Network Card",
                        "isAvailable": True,
                        "currentHolder": None
                    }
                ]
            case ItemTypes.IO_CABLE:
                return [
                    {
                        "itemId": "8",
                        "cableId": "0",
                        "inventorySerial": "ICF-00009",
                        "type": "Power",
                        "version": None,
                        "length": "12",
                        "usbConnectorA": None,
                        "usbConnectorB": None,
                        "outputVolts": "5",
                        "outputMilliamps": "1400",
                        "isAvailable": True,
                        "currentHolder": None
                    }, {
                        "itemId": "9",
                        "cableId": "0",
                        "inventorySerial": "ICF-00010",
                        "type": "Power",
                        "version": None,
                        "length": "12",
                        "usbConnectorA": None,
                        "usbConnectorB": None,
                        "outputVolts": "5",
                        "outputMilliamps": "1400",
                        "isAvailable": True,
                        "currentHolder": None
                    }, {
                        "itemId": "10",
                        "cableId": "0",
                        "inventorySerial": "ICF-00011",
                        "type": "Power",
                        "version": None,
                        "length": "12",
                        "usbConnectorA": None,
                        "usbConnectorB": None,
                        "outputVolts": "5",
                        "outputMilliamps": "1400",
                        "isAvailable": True,
                        "currentHolder": None
                    }
                ]
        return []
    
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
        
        # necessary to make type checking happy, but in the real module
        # this will always return a user (isValidLogin is called first)
        raise Exception("User email could not be found")

    def readAllUsers(self) -> list[User]: ...
    def readCurrentRecordsOfUser(self, email: str): pass
    def readRecord(self, id: str): pass
    def readRecordsOverdueInNumDays(self): pass


class Book():
    properties: dict

    def getDisplayKey(self):
        return "title"