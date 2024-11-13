import datetime

from python_backend.inventoryItem import InventoryItem
from python_backend.user import User
from python_backend.inventoryItemAttributes import ItemAttributes
from python_backend.inventoryItem import InventoryItem
from python_backend.exceptions import InvalidLoginError, EntryAlreadyExistsError
from python_backend.labTypes import ItemTypes



class MockDatabase():
    """
    A class made to return static data for use in developing the API.
    Does not actually connect to anything, and the data does not change.
    """

    def isValidLogin(self, email, password):
        if (email == "tyler.durden@utsa.edu" and password == "abc123"):
            return True
        if (email == "john.smith@utsa.edu" and password == "password"):
            return True
        
        raise InvalidLoginError
    
    def getNewInventorySerial(self) -> str:
        return "ICF-1000"
    
    def readItemTypeBySerial(self, serial: str) -> str:
        return ItemTypes.BOOK
    
    def createUser(self, email: str, firstName: str, lastName: str, hashedPassword: str, phone: str = "") -> None:
        if (email == "tyler.durden@utsa.edu" or email == "john.smith@utsa.edu"):
            raise EntryAlreadyExistsError
        return

    def modifyUserFreeze(self, id: int, state: bool) -> None: ...
    def modifyUserAdmin(self, id: int, state: bool) -> None: ...
    
    def readAuthors(self) -> list[str]:
        return ["Dan Abnett", "OccupyTheWeb", "Glen Cook", "Brandon Sanderson"]
    
    def readManufacturers(self) -> list[str]:
        return ["YI", "Corsair", "LG", "HP", "Razor", "TP-Link"]

    def readEquipmentTypes(self) -> list[str]:
        return ["Card Reader", "Network Card", "Laptop", "Desktop"]
        
    def readDeviceTypes(self) -> list[str]:
        return ["Camera", "Printer", "LightHub", "Thermostat"]

    def readAddressTypes(self) -> list[str]:
        return ["IPv4", "IPv6", "MAC"]
    
    def readFeatures(self) -> list[str]:
        return ["Camera", "Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "802.11b", "802.11g", "802.11n", "802.15.4", "Bluetooth LE"]
    
    def readUserById(self, id: int) -> dict | None:
        return {
                "id": "0",
                "firstName": "Tyler",
                "lastName": "Durden",
                "email": "tyler.durden@utsa.edu",
                "phone": "(210) 555-1234",
                "isAdmin": True,
                "isFrozen": False
            }
    
    def readUserByEmail(self, email: str) -> dict | None:
        if (email == "tyler.durden@utsa.edu"):
            return {
                "id": "0",
                "firstName": "Tyler",
                "lastName": "Durden",
                "email": "tyler.durden@utsa.edu",
                "phone": "(210) 555-1234",
                "isAdmin": True,
                "isFrozen": False
            }
        if (email == "john.smith@utsa.edu"):
            return {
                "id": "1",
                "firstName": "John",
                "lastName": "Smith",
                "email": "john.smith@utsa.edu",
                "phone": "(210) 555-4321",
                "isAdmin": False,
                "isFrozen": False
            }
        return None
        
        # necessary to make type checking happy, but in the real module
        # this will always return a user (isValidLogin is called first)
        raise Exception("User email could not be found")

    def readAllUsers(self) -> list[dict]: 
        return [{
            "id": "0",
            "email": "tyler.durden@utsa.edu",
            "firstName": "Tyler",
            "lastName": "Durden",
            "phone": "210.555.1234",
            "isAdmin": True,
            "isFrozen": False
        }, {
            "id": "1",
            "email": "john.smith@utsa.edu",
            "firstName": "John",
            "lastName": "Smith",
            "phone": "210.555.1234",
            "isAdmin": False,
            "isFrozen": False
        }, {
            "id": "2",
            "email": "jane.doe@utsa.edu",
            "firstName": "Jane",
            "lastName": "Doe",
            "phone": "210.555.1234",
            "isAdmin": False,
            "isFrozen": False
        }, {
            "id": "3",
            "email": "edward.norton@utsa.edu",
            "firstName": "Edward",
            "lastName": "Norton",
            "phone": "210.555.1234",
            "isAdmin": False,
            "isFrozen": False
        }, {
            "id": "4",
            "email": "margot.robbie@utsa.edu",
            "firstName": "Margot",
            "lastName": "Robbie",
            "phone": "210.555.1234",
            "isAdmin": False,
            "isFrozen": True
        }]
    
    def readOpenRecordsOfUser(self, id: int):
        return [{
            "id": "1",
            "userId": "0",
            "name": "Linux Basics for Hackers",
            "inventorySerial": "ICF-1012",
            "itemType": ItemTypes.BOOK,
            "dateCheckedOut": self.__formatDate("2024-08-22 10:30-06:00"),
            "dateDue": self.__formatDate("2024-09-22 10:30-06:00"),
            "dateCheckedIn": None,
            "daysRemaining": 1
        }, {
            "id": "2",
            "userId": "0",
            "name": "Raspberry Pi 2 Kit",
            "inventorySerial": "ICF-1001",
            "itemType": ItemTypes.EQUIPMENT,
            "dateCheckedOut": self.__formatDate("2024-08-22 10:30-06:00"),
            "dateDue": self.__formatDate("2024-09-20 10:30-06:00"),
            "dateCheckedIn": None,
            "daysRemaining": -1
        }]
    
    def readRecord(self, id: int) -> dict:
        return {
            "id": "3",
            "userId": "4",
            "name": "USB Wi-Fi Network Adapter",
            "inventorySerial": "ICF-1002",
            "itemType": ItemTypes.EQUIPMENT,
            "dateCheckedOut": self.__formatDate("2024-08-22 10:31-06:00"),
            "dateDue": self.__formatDate("2024-09-22 10:31-06:00"),
            "dateCheckedIn": self.__formatDate("2024-09-19 11:20-06:00"),
            "daysRemaining": 4
        }
        
    def readAllRecordsOfUser(self, id: int) -> list[dict]:
        return [{
            "id": "1",
            "userId": "0",
            "name": "Linux Basics for Hackers",
            "inventorySerial": "ICF-1012",
            "itemType": ItemTypes.BOOK,
            "dateCheckedOut": self.__formatDate("2024-08-22 10:30-06:00"),
            "dateDue": self.__formatDate("2024-09-22 10:30-06:00"),
            "dateCheckedIn": None,
            "daysRemaining": 1
        }, {
            "id": "2",
            "userId": "0",
            "name": "Raspberry Pi 2 Kit",
            "inventorySerial": "ICF-1001",
            "itemType": ItemTypes.EQUIPMENT,
            "dateCheckedOut": self.__formatDate("2024-08-22 10:30-06:00"),
            "dateDue": self.__formatDate("2024-09-20 10:30-06:00"),
            "dateCheckedIn": None,
            "daysRemaining": -1
        }, {
            "id": "3",
            "userId": "0",
            "name": "USB Wi-Fi Network Adapter",
            "inventorySerial": "ICF-1002",
            "itemType": ItemTypes.EQUIPMENT,
            "dateCheckedOut": self.__formatDate("2024-08-22 10:31-06:00"),
            "dateDue": self.__formatDate("2024-09-22 10:31-06:00"),
            "dateCheckedIn": self.__formatDate("2024-09-19 11:20-06:00"),
            "daysRemaining": None
        }]
    
    def readRecordsOverdueInNumDays(self): ...

    def __formatDate(self, timestamp: str) -> str:
        # make a timezone object
        cstTimezone = datetime.timezone(-datetime.timedelta(hours=6))
        
        # create a datetime object from a timestamp
        obj = datetime.datetime.fromisoformat(timestamp)
        
        # make a naive datetime object aware by providing it with a timezone
        # obj = obj.replace(tzinfo=cstTimezone)
        
        # convert from one timezone to another (UTC here)
        obj = obj.astimezone(datetime.timezone.utc)  # records' timestamps are stored in UTC
        
        return obj.isoformat()
    
    def readItem(self, serial: str) -> dict:
        return {
            "itemId": "0",
            "id": "0",
            "itemType": ItemTypes.BOOK,
            "inventorySerial": "ICF-00001",
            "title": "Linux Basics for Hackers",
            "authors": ["OccupyTheWeb"],
            "isbn": "9781593278557",
            "year": "2019",
            "pageCount": "211",
            "edition": "1st",
            "isAvailable": True,
            "currentHolder": None
        }
    
    def readAllItemGroupsByType(self, type: str) -> list[dict]:
        match type:
            case ItemTypes.BOOK:
                return [
                    {
                        "id": "0",
                        "itemType": ItemTypes.BOOK,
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
                        "id": "1",
                        "itemType": ItemTypes.BOOK,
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
                        "id": "2",
                        "itemType": ItemTypes.BOOK,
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
            case ItemTypes.DEVICE:
                return [
                    {
                        "id": "0",
                        "itemType": ItemTypes.DEVICE,
                        "name": "YI 1080p Home Camera",
                        "manufacturer": "YI",
                        "type": "Camera",
                        "features": ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
                        "model": "1080p Home Camera",
                        "version": None,
                        "addresses": None,
                        "numAvailable": "4",
                        "numTotal": "5",
                        "inventorySerials": ["ICF-00006", "ICF-00007", "ICF-00008"]
                    }, {
                        "id": "1",
                        "itemType": ItemTypes.DEVICE,
                        "name": "Ring Doorbell",
                        "manufacturer": "Ring",
                        "type": "Camera",
                        "features": ["Camera", "Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Motion Sensing"],
                        "model": "1080p HD Video",
                        "version": None,
                        "addresses": None,
                        "numAvailable": "1",
                        "numTotal": "1",
                        "inventorySerials": ["ICF-00018"]
                    }, {
                        "id": "2",
                        "itemType": ItemTypes.DEVICE,
                        "name": "Google Nest Learning Thermostat",
                        "manufacturer": "Google",
                        "type": "Thermostat",
                        "features": ["Camera", "Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "802.11b", "802.11g", "802.11n", "802.15.4", "Bluetooth LE"],
                        "model": "Nest Learning Thermostat",
                        "version": "3rd Gen",
                        "addresses": None,
                        "numAvailable": "0",
                        "numTotal": "1",
                        "inventorySerials": ["ICF-00019"]
                    }
                ]
            case ItemTypes.EQUIPMENT:
                return [
                    {
                        "id": "0",
                        "itemType": ItemTypes.EQUIPMENT,
                        "name": "Raspberry Pi 2 Kit",
                        "manufacturer": "Raspberry Pi Foundation",
                        "features": ["Bluetooth LE", "Wi-Fi 2.4GHz"],
                        "type": "Computer",
                        "numAvailable": "4",
                        "numTotal": "7",
                        "inventorySerials": ["ICF-00014", "ICF-00015", "ICF-00016"]
                    }, {
                        "id": "1",
                        "itemType": ItemTypes.EQUIPMENT,
                        "name": "ALFA USB Wi-Fi 802.11ax Network Adapter",
                        "manufacturer": "ALFA",
                        "features": ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
                        "type": "Network Card",
                        "numAvailable": "2",
                        "numTotal": "2",
                        "inventorySerials": ["ICF-00004", "ICF-00005"]
                    }, {
                        "id": "2",
                        "itemType": ItemTypes.EQUIPMENT,
                        "name": "Work Laptop",
                        "manufacturer": "Dell",
                        "features": ["Wi-Fi 2.4 GHz", "USB 3.0", "Camera"],
                        "type": "Computer",
                        "numAvailable": "1",
                        "numTotal": "1",
                        "inventorySerials": ["ICF-00017"]
                    }
                ]
            case ItemTypes.CABLE:
                return [
                    {
                        "id": "0",
                        "itemType": ItemTypes.CABLE,
                        "type": "Power",
                        "version": None,
                        "length": "12",
                        "usbConnectorA": None,
                        "usbConnectorB": None,
                        "outputVolts": "5",
                        "outputMilliamps": "1400",
                        "numAvailable": "5",
                        "numTotal": "5",
                        "inventorySerials": ["ICF-00009", "ICF-00010", "ICF-00011"]
                    }, {
                        "id": "1",
                        "itemType": ItemTypes.CABLE,
                        "type": "Ethernet",
                        "version": "5e",
                        "length": "36",
                        "usbConnectorA": None,
                        "usbConnectorB": None,
                        "outputVolts": None,
                        "outputMilliamps": None,
                        "numAvailable": "10",
                        "numTotal": "10",
                        "inventorySerials": ["ICF-00020", "ICF-00021", "ICF-00022"]
                    }, {
                        "id": "2",
                        "itemType": ItemTypes.CABLE,
                        "type": "Lightning",
                        "version": None,
                        "length": "36",
                        "usbConnectorA": None,
                        "usbConnectorB": None,
                        "outputVolts": None,
                        "outputMilliamps": None,
                        "numAvailable": "2",
                        "numTotal": "2",
                        "inventorySerials": ["ICF-00023", "ICF-00024", "ICF-00025"]
                    }
                ]
                
        return []
        
    def readAllItemsById(self, type: str, id: int) -> list[dict]:
        match type:
            case ItemTypes.BOOK:
                return [
                    {
                        "itemId": "0",
                        "id": "0",
                        "itemType": ItemTypes.BOOK,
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
                        "id": "0",
                        "itemType": ItemTypes.BOOK,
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
                        "id": "0",
                        "itemType": ItemTypes.BOOK,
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
                        "id": "0",
                        "itemType": ItemTypes.DEVICE,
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
                        "id": "0",
                        "itemType": ItemTypes.DEVICE,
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
                        "id": "0",
                        "itemType": ItemTypes.DEVICE,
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
                        "id": "1",
                        "itemType": ItemTypes.EQUIPMENT,
                        "inventorySerial": "ICF-00004",
                        "name": "ALFA USB Wi-Fi 802.11ax Network Adapter",
                        "manufacturer": "ALFA",
                        "features": ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
                        "type": "Network Card",
                        "isAvailable": True,
                        "currentHolder": None
                    }, {
                        "itemId": "4",
                        "id": "1",
                        "itemType": ItemTypes.EQUIPMENT,
                        "inventorySerial": "ICF-00005",
                        "name": "ALFA USB Wi-Fi 802.11ax Network Adapter",
                        "manufacturer": "ALFA",
                        "features": ["Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "Wi-Fi 6 GHz", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "USB 3.0"],
                        "type": "Network Card",
                        "isAvailable": True,
                        "currentHolder": None
                    }
                ]
            case ItemTypes.CABLE:
                return [
                    {
                        "itemId": "8",
                        "id": "0",
                        "itemType": ItemTypes.CABLE,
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
                        "id": "0",
                        "itemType": ItemTypes.CABLE,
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
                        "id": "0",
                        "itemType": ItemTypes.CABLE,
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


# this is the beginnings of essentially building an ORM. just use an ORM.
class Book():
    properties: dict

    def getDisplayKey(self):
        return "title"