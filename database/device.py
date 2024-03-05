from enum import Enum
from database.abstracts import Inventory


class DeviceType(Enum):
    CAMERA = 1
    LOCK = 2


type = DeviceType.CAMERA


class Device(Inventory):
    deviceId: int
    deviceName: str
    manufacturer: str
    model: str
    version: str
    modelYear: int
    serialNumber: str
    deviceNotes: str
    deviceType: DeviceType  # Enum or dict?

    def __init__(self, *args):
        """
        Will accept an argument list, or a dictionary with the appropriate key/value pairs.

        inventorySerial, deviceId, deviceName, manufacturer, model, version, modelYear, serialNumber, deviceNotes, deviceType, locationId, projectId, listOfPictureIds, 
        """

        if len(args) == 13:
            inventorySerial, deviceId, deviceName, manufacturer, model, version, modelYear, serialNumber, deviceNotes, deviceType, locationId, projectId, listOfPictureIds = args

            super().__init__(inventorySerial, locationId, projectId, listOfPictureIds)

            self.deviceId = deviceId
            self.deviceName = deviceName
            self.manufacturer = manufacturer
            self.model = model
            self.version = version
            self.modelYear = modelYear
            self.serialNumber = serialNumber
            self.deviceNotes = deviceNotes
            self.deviceType = deviceType
            return
        elif len(args) == 1 and isinstance(args, tuple):
            if isinstance(args[0], dict):
                dictionary = args[0]
                super().__init__(dictionary["inventorySerial"], dictionary["locationId"], dictionary["projectId"], dictionary["listOfPictureIds"])
                self.deviceId = dictionary["deviceId"]
                self.deviceName = dictionary["deviceName"]
                self.manufacturer = dictionary["manufacturer"]
                self.model = dictionary["model"]
                self.version = dictionary["version"]
                self.modelYear = dictionary["modelYear"]
                self.serialNumber = dictionary["serialNumber"]
                self.deviceNotes = dictionary["deviceNotes"]
                self.deviceType = dictionary["deviceType"]
                return
        else:
            raise Exception(f"something went wrong creating Device object: args {len(args)} of 7, type {type(args)}\n{print(args)}")
