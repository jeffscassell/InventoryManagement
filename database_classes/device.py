from enum import Enum
from abstracts import DatabaseItem


class DeviceType(Enum):
    CAMERA = 1
    LOCK = 2


class Device(DatabaseItem):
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