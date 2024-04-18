from .device import Device
from .abstracts import Database, DatabaseItem

class DeviceDao(DatabaseItem):
    
    def create(self, database: Database, device: Device): pass
        # INSERT INTO inventory JOIN device -- choose device type and manufacturer from list
            # if we don't have an existing manufacturer that we want, insert into manufacturer
            # if we don't have an existing device_type, insert into device_type
        # INSERT INTO device_active_features
        # INSERT INTO device_address


    def read(self, database: Database, inventorySerial: str): pass


    def update(self, database: Database, device: Device): pass


    def delete(self, database: Database, device: Device): pass