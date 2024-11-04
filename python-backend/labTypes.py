from enum import StrEnum


class ItemTypes(StrEnum):
    BOOK = "Books"
    DEVICE = "Devices"
    EQUIPMENT = "Equipment"
    CABLE = "Cables"
    
class AddressTypes(StrEnum):
    IPV4 = "IPv4"
    IPV6 = "IPv6"
    MAC = "MAC"
    
class BookProperties(StrEnum):
    TITLE = "title"
    AUTHORS = "authors"
    ISBN = "isbn"
    EDITION = "edition"
    PAGE_COUNT = "pageCount"
    YEAR = "year"