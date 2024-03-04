#from enum import Enum
from database.inventory import Inventory

class Device(Inventory):
    deviceId: int
    deviceName: str
    manufacturer: str
    model: str
    version: str
    modelYear: int
    serialNumber: str
    deviceNotes: str
    deviceType: dict  # Enum instead?