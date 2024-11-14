from enum import StrEnum
from typing import TypedDict
import datetime



#? also store in database?
class ItemTypes(StrEnum):
    BOOK = "Books"
    DEVICE = "Devices"
    EQUIPMENT = "Equipment"
    CABLE = "Cables"

class UserDict(TypedDict):
    id: str
    firstName: str
    lastName: str
    email: str
    phone: str
    isAdmin: bool
    isFrozen: bool

class JwtToken(TypedDict):
    user: UserDict
    exp: datetime.datetime
    iat: datetime.datetime
    sub: str

#* temporary, since we plan on using the database to store this info
class AddressTypes(StrEnum):
    IPV4 = "IPv4"
    IPV6 = "IPv6"
    MAC = "MAC"

# don't think we're actually using this
# class BookProperties(StrEnum):
#     TITLE = "title"
#     AUTHORS = "authors"
#     ISBN = "isbn"
#     EDITION = "edition"
#     PAGE_COUNT = "pageCount"
#     YEAR = "year"