from .inventory_index import InventoryIndex
from .abstracts import Database
from .inventory_item import InventoryItem

class InventoryItemDao():
    database: Database

    def __init__(self, database: Database):
        self.database = database


    def getDeviceBySerial(self, inventorySerial: str) -> InventoryItem:
        firstDataframe = self.database.readInventoryAttributes(inventorySerial)
        