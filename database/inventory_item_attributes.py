class InventoryItemAttributes():
    __properties: dict = {}


    def __init__(self, properties: dict) -> None:
        self.__properties = properties

    def getProperties(self) -> dict:
        return self.__properties
    
    def getProperty(self, property: str) -> object:
        return self.__properties.get(property)
    
