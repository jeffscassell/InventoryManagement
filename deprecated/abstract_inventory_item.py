from .abstract_database_item import DatabaseItem
from .abstract_inventory_item_dao import InventoryItemDao
from .database_interface_mysql import MySqlDatabaseInterface

from abc import ABC, abstractmethod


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
            isBroken: bool,
            sqlInterface: MySqlDatabaseInterface
        ):

        self.inventorySerial = inventorySerial
        self.inventoryName = inventoryName
        self.isBroken = isBroken

        super().__init__(sqlInterface)
        

    def updateSqlInterface(): pass