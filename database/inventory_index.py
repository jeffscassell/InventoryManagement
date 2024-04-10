from abstracts import DatabaseItem, MySqlDatabaseInterface

class InventoryIndex(DatabaseItem):
    inventorySerial: str
    inventoryTable: str
    locationId: int
    projectId: int
    portraitPictureId: int
    frontPictureId: int
    rearPictureId: int

    def __init__(
            self,
            inventorySerial: str,
            inventoryTable: str,
            locationId: int,
            projectId: int = None,
            portraitPictureId: int = None,
            frontPictureId: int = None,
            rearPictureId: int = None
        ):

        self.inventorySerial = inventorySerial
        self.inventoryTable = inventoryTable
        self.locationId = locationId
        self.projectId = projectId
        self.portraitPictureId = portraitPictureId
        self.frontPictureId = frontPictureId
        self.rearPictureId = rearPictureId
        
        self.updateSqlInterface()
        super().__init__(self.sqlInterface)

    def updateSqlInterface(self):
        table = "inventory_index"
        primaryKeyName = "inventorySerial"
        primaryKey = self.inventorySerial
        columnsList = (
            "inventorySerial",
            "inventoryTable",
            "locationId",
            "projectId",
            "portraitPictureId",
            "frontPictureId",
            "rearPictureId"
        )
        valuesList = (
            self.inventorySerial,
            self.inventoryTable,
            self.locationId,
            self.projectId,
            self.portraitPictureId,
            self.frontPictureId,
            self.rearPictureId
        )
        self.sqlInterface = MySqlDatabaseInterface(table, primaryKeyName, primaryKey, columnsList, valuesList)