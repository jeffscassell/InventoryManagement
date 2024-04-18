from .abstracts import InventoryItem
from .database_mysql_interface import MySqlDatabaseInterface


class Device(InventoryItem):

    # required
    manufacturer: str
    deviceType: str

    # optional
    model: str
    modelYear: int
    version: str
    serialNumber: str
    deviceNotes: str

    # optional lists/dicts
    networkProtocolList: list  # ["2.4 GHz Wi-Fi", "5 GHz Wi-Fi", ...]
    deviceAddressDict: dict  # {"IPv4": "10.10.10.10", "MAC": "01:02:03:04:05:06", ...}
    featureList: list  # ["Microphone", "Camera", ...]

    # TODO needs KW args?
    def __init__(self,
            inventorySerial: str,
            inventoryName: str,
            isBroken: bool,
            manufacturer: str,
            deviceType: str,

            model: str = None,
            modelYear: int = None,
            version: str = None,
            serialNumber: str = None,
            deviceNotes: str = None,
            
            networkProtocolList: list = None,
            deviceAddressDict: dict = None,
            featureList: list = None
        ):
        
        self.manufacturer = manufacturer
        self.deviceType = deviceType

        self.model = model
        self.modelYear = modelYear
        self.version = version
        self.serialNumber = serialNumber
        self.deviceNotes = deviceNotes

        self.networkProtocolList = networkProtocolList
        self.deviceAddressDict = deviceAddressDict
        self.featureList = featureList

        self.updateSqlInterface()
        super().__init__(inventorySerial, inventoryName, isBroken, self.sqlInterface)


    def updateSqlInterface(self) -> None:
        primaryTable = "inventory"
        secondaryTable = "NATURAL JOIN device"
        mainKeyName = "inventory_serial"
        mainKeyValue = self.inventorySerial
        columnsList = (
            "deviceId",
            "deviceName",
            "manufacturer",
            "model",
            "modelYear",
            "version",
            "serialNumber",
            "deviceNotes",
            "deviceType",
            "ipv4Address",
            "ipv6Address",
            "macAddress",
            "hasWifi2Ghz",
            "hasWifi5Ghz",
            "hasZigbee",
            "hasBluetooth",
            "hasCamera",
            "hasMicrophone"
        )
        valuesList = (
            self.deviceId,
            self.deviceName,
            self.manufacturer,
            self.model,
            self.modelYear,
            self.version,
            self.serialNumber,
            self.deviceNotes,
            self.deviceType,
            self.ipv4Address,
            self.ipv6Address,
            self.macAddress,
            self.hasWifi2Ghz,
            self.hasWifi5Ghz,
            self.hasZigbee,
            self.hasBluetooth,
            self.hasCamera,
            self.hasMicrophone
        )

        self.sqlInterface = MySqlDatabaseInterface(
            primaryTable,
            mainKeyName,
            mainKeyValue,
            columnsList,
            valuesList
        )