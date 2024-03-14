from .device import Device
from .abstracts import Database, DatabaseItem

class DeviceDao(DatabaseItem):
    database: Database

    def __init__(self, database: Database):
        self.database = database
    