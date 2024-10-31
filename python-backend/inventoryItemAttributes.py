class InventoryItemAttributes():
    __properties: dict = {}


    def __init__(self, properties: dict) -> None:
        self.__properties = properties

    def setProperty(self, property: str, value: object) -> None:
        self.__properties[property] = value
    
    def getProperty(self, property: str) -> object:
        return self.__properties.get(property)

    def getProperties(self) -> dict:
        return self.__properties