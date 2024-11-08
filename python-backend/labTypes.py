from enum import StrEnum



#? also store in database?
class ItemTypes(StrEnum):
    BOOK = "Books"
    DEVICE = "Devices"
    EQUIPMENT = "Equipment"
    CABLE = "Cables"
    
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