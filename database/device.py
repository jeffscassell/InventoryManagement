from enum import Enum
from .abstracts import DatabaseItem
from .database_mysql_interface import MySqlDatabaseInterface


class DeviceType(Enum):
    CAMERA = 1
    LOCK = 2
    DOORBELL = 3
    THERMOSTAT = 4
    OTHER = 99


class Device(DatabaseItem):

    deviceId: int
    deviceName: str
    manufacturer: str
    model: str
    modelYear: int
    version: str
    serialNumber: str
    deviceNotes: str
    deviceType: DeviceType
    ipv4Address: str
    ipv6Address: str
    macAddress: str
    hasWifi2Ghz: bool
    hasWifi5Ghz: bool
    hasZigbee: bool
    hasBluetooth: bool
    hasCamera: bool
    hasMicrophone: bool

    def __init__(self,
            deviceId: int,
            deviceName: str,
            manufacturer: str,
            model: str,
            modelYear: int,
            version: str,
            serialNumber: str,
            deviceNotes: str,
            deviceType: DeviceType,
            ipv4Address: str = None,
            ipv6Address: str = None,
            macAddress: str = None,
            hasWifi2Ghz: bool = None,
            hasWifi5Ghz: bool = None,
            hasZigbee: bool = None,
            hasBluetooth: bool = None,
            hasCamera: bool = None,
            hasMicrophone: bool = None
        ):
        
        self.deviceId = deviceId
        self.deviceName = deviceName
        self.manufacturer = manufacturer
        self.model = model
        self.modelYear = modelYear
        self.version = version
        self.serialNumber = serialNumber
        self.deviceNotes = deviceNotes

        if isinstance(deviceType, str):
            deviceType = DeviceType[deviceType]
        self.deviceType = deviceType

        self.ipv4Address = ipv4Address
        self.ipv6Address = ipv6Address
        self.macAddress = macAddress
        self.hasWifi2Ghz = hasWifi2Ghz
        self.hasWifi5Ghz = hasWifi5Ghz
        self.hasZigbee = hasZigbee
        self.hasBluetooth = hasBluetooth
        self.hasCamera = hasCamera
        self.hasMicrophone = hasMicrophone

        self.updateSqlInterface()
        super().__init__(self.sqlInterface)

    def updateSqlInterface(self) -> None:
        primaryTable = "inventory"
        secondaryTable = "NATURAL JOIN device"
        mainKeyName = "inventory_serial"
        mainKeyValue = self.inventorySerial
        inventoryType = "device"

        # subTablesList = ["inventory","device","device_active_features","device_type"]
        # deviceTypeId = selectType('device'); #"(SELECT inventory_type_id FROM inventory_type WHERE inventory_type_tableName = '{device}')"  # references table inventory_type for Device -- should we do this referencing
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
            self.deviceType.name,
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
            table,
            primaryKeyName,
            primaryKey,
            columnsList,
            valuesList
        )