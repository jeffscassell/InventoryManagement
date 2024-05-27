from ..database.abstract_database import Database
from .abstract_inventory_item import InventoryItem

class InventoryItemHandler():

    def __init__(self, database: Database):
        self.database = database


    def checkInInventory(self, inventoryItem: InventoryItem): pass


    def addNewInventory(self, inventoryItem: InventoryItem): pass


    def updateInventory(self, inventoryItem: InventoryItem): pass


    def deleteInventory(self, inventoryItem: InventoryItem):
        inventoryItem.dao.delete(self.database, inventoryItem)