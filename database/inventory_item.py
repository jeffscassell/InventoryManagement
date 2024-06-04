from .inventory_item_attributes import InventoryItemAttributes

class InventoryItem():
    """ A class for inventory objects. """


    inventorySerial: str
    inventoryName: str
    isBroken: bool
    attributes: InventoryItemAttributes
    # TODO add picture, location


    def __init__(
            self,
            inventorySerial: int,
            inventoryName: str,
            isBroken: bool,
            attributes: InventoryItemAttributes
        ):

        self.inventorySerial = inventorySerial
        self.inventoryName = inventoryName
        self.isBroken = isBroken
        self.attributes = attributes
    
    def getAttributes(self) -> InventoryItemAttributes:
        return self.attributes