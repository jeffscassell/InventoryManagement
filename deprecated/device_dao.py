from .device import Device
from ..database.abstract_database import Database
from .abstract_database_item import DatabaseItem
from database.database_interface_mysql import MySqlDatabaseInterface
from pandas import DataFrame

class DeviceDao(DatabaseItem):
    
    def create(self, database: Database, device: Device): pass
        # INSERT INTO inventory JOIN device -- choose device type and manufacturer from list
            # if we don't have an existing manufacturer that we want, insert into manufacturer
            # if we don't have an existing device_type, insert into device_type
        # INSERT INTO device_active_features
        # INSERT INTO device_address


    def read(self, database: Database, inventorySerial: str) -> Device:
        device, databaseInterface = database.readInventoryItem(inventorySerial)


    def update(self, database: Database, device: Device) -> int: pass


    def delete(self, database: Database, device: Device): pass


    def build(self,
            entityDataFrame: DataFrame,
            databaseInterface: MySqlDatabaseInterface
            # database: Database,
            # inventoryName: str,
            # manufacturer: str,
            # deviceType: str,

            # model: str = None,
            # modelYear: int = None,
            # version: str = None,
            # serialNumber: str = None,
            # deviceNotes: str = None,
            
            # attribute subTables
            # networkProtocolList: list = None,
            # deviceAddressDict: dict = None,
            # featureList: list = None
        ) -> Device:
        
        # TODO add validation

        # possible race condition. implement exception handling further down the road to request another serial
        # if you try to input a serial that already exists, if it becomes an issue
        inventorySerial = database.getNewInventorySerial()

        return Device(
            inventorySerial,
            inventoryName,
            0,
            manufacturer,
            deviceType,
            model,
            modelYear,
            version,
            serialNumber,
            deviceNotes,
            networkProtocolList,
            deviceAddressDict,
            featureList
        )