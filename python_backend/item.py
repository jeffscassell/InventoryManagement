from python_backend.itemAttributes import ItemAttributes

class Item():
    """ A class for inventory item instances. """

    inventorySerial: str
    isAvailable: bool
    itemType: str
    attributes: ItemAttributes
    # TODO add picture, location


    def __init__(
            self,
            inventorySerial: str,
            isAvailable: bool,
            itemType: str,
            attributes: ItemAttributes
        ):

        self.inventorySerial = inventorySerial
        self.isAvailable = isAvailable
        self.itemType = itemType
        self.attributes = attributes
    
    def getAttributes(self) -> ItemAttributes:
        return self.attributes