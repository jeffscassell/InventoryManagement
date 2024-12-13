from enum import StrEnum
import datetime



#? also store in database?
class ItemTypes(StrEnum):
    BOOK = "Books"
    DEVICE = "Devices"
    EQUIPMENT = "Equipment"
    CABLE = "Cables"

class AddressTypes(StrEnum):
    IPV4 = "IPv4"
    IPV6 = "IPv6"
    MAC = "MAC"

cableTypes = ["Ethernet", "Power", "Power Adaptor", "USB", "Lightning", "Thunderbolt"]
usbConnectors = ["USB-A", "USB-B", "USB-C", "Mini", "Micro", "Lightning", "Other"]

class UserDict(dict):
    id: str
    firstName: str
    lastName: str
    email: str
    phone: str
    records: str
    isAdmin: bool
    isFrozen: bool

class JwtToken(dict):
    user: UserDict
    exp: datetime.datetime
    iat: datetime.datetime
    sub: str

# don't think we're actually using this
# class BookProperties(StrEnum):
#     TITLE = "title"
#     AUTHORS = "authors"
#     ISBN = "isbn"
#     EDITION = "edition"
#     PAGE_COUNT = "pageCount"
#     YEAR = "year"