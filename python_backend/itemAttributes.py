from typing import Any



class ItemAttributes():
    __properties: dict = {}


    def __init__(self, **kwargs) -> None:
        properties = {}
        
        for key, value in kwargs.items():
            properties[key] = value
        
        self.__properties = properties

    def setProperty(self, property: str, value: object) -> None:
        self.__properties[property] = value
    
    def getProperty(self, property: str, default: Any = None) -> Any:
        return self.__properties.get(property, default)

    def getProperties(self) -> dict:
        return self.__properties