from python_backend.inventoryItemAttributes import ItemAttributes

class InventoryItem():
    """ A class for inventory objects. """


    inventorySerial: str
    inventoryName: str
    isBroken: bool
    attributes: ItemAttributes
    # TODO add picture, location


    def __init__(
            self,
            inventorySerial: str,
            inventoryName: str,
            isBroken: bool,
            attributes: ItemAttributes
        ):

        self.inventorySerial = inventorySerial
        self.inventoryName = inventoryName
        self.isBroken = isBroken
        self.attributes = attributes
    
    def getAttributes(self) -> ItemAttributes:
        return self.attributes