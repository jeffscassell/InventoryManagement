from .abstract_database_item import InventoryItem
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
        inventoryType: str

        # primaryTable = "inventory"
        # secondaryTable = "NATURAL JOIN device"
        # mainKeyName = "inventory_serial"
        # mainKeyValue = self.inventorySerial
        # inventoryType = "device"

        # # subTablesList = ["inventory","device","device_active_features","device_type"]
        # # deviceTypeId = selectType('device'); #"(SELECT inventory_type_id FROM inventory_type WHERE inventory_type_tableName = '{device}')"  # references table inventory_type for Device -- should we do this referencing
        # primaryTable = "inventory"
        # secondaryTable = "NATURAL JOIN device"
        # mainKeyName = "inventory_serial"
        # mainKeyValue = self.inventorySerial
        # deviceTypeId = ()  # references table inventory_type for Device -- should we do this referencing
        # columnsList = (
        #     "manufacturer",
        #     "model",
        #     "modelYear",
        #     "version",
        #     "serialNumber",
        #     "deviceNotes",
        #     "deviceType"
        # )
        # valuesList = (
        #     self.manufacturer,
        #     self.model,
        #     self.modelYear,
        #     self.version,
        #     self.serialNumber,
        #     self.deviceNotes,
        #     self.deviceType,
        # )

        self.sqlInterface = MySqlDatabaseInterface(
            primaryTable,
            mainKeyName,
            mainKeyValue,
            columnsList,
            valuesList
        )