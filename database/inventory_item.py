from ..deprecated.abstract_database_item import DatabaseItem
from ..deprecated.abstract_inventory_item_dao import InventoryItemDao

from abc import ABC


class InventoryItem(DatabaseItem, ABC):
    """ An abstract base class for inventory objects. """


    inventorySerial: str
    inventoryName: str
    isBroken: bool
    dao: InventoryItemDao
    # TODO add picture, location


    def __init__(
            self,
            inventorySerial: int,
            inventoryName: str,
            isBroken: bool
        ):

        self.inventorySerial = inventorySerial
        self.inventoryName = inventoryName
        self.isBroken = isBroken
        