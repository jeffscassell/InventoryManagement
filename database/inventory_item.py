from abstracts import DatabaseItem

class InventoryItem(DatabaseItem):
    """ An abstract base class for inventory objects. """

    inventorySerial: str
    locationId: int
    projectId: int
    listOfPictureIds: list[int]

    def __init__(
            self,
            inventorySerial: int,
            locationId: int,
            projectId: int = None,
            listOfPictureIds: list[int] = None
        ):

        self.inventorySerial = inventorySerial
        self.locationId = locationId
        self.projectId = projectId
        self.listOfPictureIds = listOfPictureIds
        