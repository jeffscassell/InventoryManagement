from ..database.abstract_database import Database
from .abstract_inventory_item import InventoryItem

from abc import ABC, abstractmethod


class InventoryItemDao(ABC):

    @abstractmethod
    def getInventoryItem(self, database: Database, inventorySerial: str): pass
    @abstractmethod
    def delete(self, database: Database, inventoryItem: InventoryItem): pass