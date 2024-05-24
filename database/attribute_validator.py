from inventory_item_attributes import InventoryItemAttributes
from abstract_database import Database


class ValidationError(Exception): ...

class AttributeValidator():
    """ A helper class with static methods for validating the attributes of individual
    types of inventory items, e.g., A Book's ISBN is the appropriate amount of digits. """

    # database: Database
    

    # def __init__(self, database: Database) -> None:
    #     self.database = database


    @staticmethod
    def validateBook(attributes: InventoryItemAttributes) -> dict[str, list]:
        errorsDict = {}

        ### REQUIRED ###
        # title
        title = attributes.getProperty("title")
        errorList = []
        if title:  # necessary so that length comparisons don't raise an exception
            if title == "":
                errorList.append("Empty title")
            if len(title) > 45:
                errorList.append("Title length exceeds 45 characters")
        else:
            raise ValidationError("Title is a required property for Book entities")
        if errorList:
            errorsDict["title"] = errorList

        # author
        author = attributes.getProperty("author")
        errorList = []
        if author:
            if author == "":
                errorList.append("Empty author")
            if len(author) > 45:
                errorList.append("Author length exceeds 45 characters")
        else:
            raise ValidationError("Author is a required property of Book entities")
        if errorList:
            errorsDict["author"] = errorList

        # ISBN
        isbn: str = attributes.getProperty("isbn")
        errorList = []
        if isbn:
            if isbn == "":
                errorList.append("Empty ISBN")
            if len(isbn) != 10 and len(isbn) != 13:
                errorList.append("ISBN must be either 10 characters (pre-2007) or 13 characters")
            if not isbn.isdecimal():
                errorList.append("ISBN must only be numbers")
        else:
            raise ValidationError("ISBN is a required property of Book entities")
        if errorList:
            errorsDict["isbn"] = errorList

        ### OPTIONAL ###
        # book edition
        edition = attributes.getProperty("edition")
        if edition:
            errorList = []
            if len(edition) > 45:
                errorList.append("Book edition exceeds 45 characters")
            if errorList:
                errorsDict["edition"] = errorList

        # publish year
        publishYear: str = attributes.getProperty("publishYear")
        if publishYear:
            errorList = []
            if not publishYear.isdecimal():
                errorList.append("Publish year must only be numbers")
            if len(publishYear) != 4:
                errorList.append("Publish year must be 4 characters")
            if errorList:
                errorsDict["publishYear"] = errorList

        # page count
        pageCount: str = attributes.getProperty("pageCount")
        if pageCount:
            errorList = []
            if not pageCount.isdecimal():
                errorList.append("Page count must only be numbers")
            if len(pageCount) > 4:
                errorList.append("Page count exceeds 4 characters")
            if errorList:
                errorsDict["pageCount"] = errorList

        return errorsDict
        
    
    @staticmethod
    def validateDevice(attributes: InventoryItemAttributes) -> dict[str, list]:
        errorsDict = {}

        ### REQUIRED ###
        # device type (should be done dynamically by the database)
        # deviceType = attributes.getProperty("deviceType")
        # errorList = []
        # if deviceType:
        #     if not self.database.isValidDeviceType(deviceType):
        #         errorList.append(f"Not a valid device type: {deviceType}")
        # else:
        #     raise ValidationError("Device type is a required property of Device entities")
        # if errorList:
        #     errorsDict["deviceType"] = errorList

        # manufacturer
        manufacturer = attributes.getProperty("manufacturer")
        errorList = []
        if manufacturer:
            if len(manufacturer) > 45:
                errorList.append("Manufacturer exceeds 45 characters")
        else:
            raise ValidationError("Manufacturer is a required property of Device entities")
        if errorList:
            errorsDict["manufacturer"] = errorList

        ### OPTIONAL ###
        # model
        model = attributes.getProperty("model")
        if model:
            errorList = []
            if len(model) > 45:
                errorList.append("Model exceeds 45 characters")
            if errorList:
                errorsDict["model"] = errorList

        # model year
        modelYear: str = attributes.getProperty("modelYear")
        if modelYear:
            errorList = []
            if not modelYear.isdecimal():
                errorList.append("Model year must be numbers")
            if len(modelYear) != 4:
                errorList.append("Model year must be 4 characters")
            if errorList:
                errorsDict["modelYear"] = errorList

        # version
        version = attributes.getProperty("version")
        if version:
            errorList = []
            if len(version) > 32:
                errorList.append("Version exceeds 32 characters")
            if errorList:
                errorsDict["version"] = errorList

        # serial number -- should be removed: we don't care about the device's already-existing serial number, do we?
        return errorsDict
    

    @staticmethod
    def validateIO_Cable(attributes: InventoryItemAttributes) -> dict[str, list]:

        def isFloat(var: str) -> bool:
            try:
                float(var)
                return True
            except ValueError:
                return False
        
        errorsDict = {}

        ### REQUIRED ###
        # cable length in feet
        cableLength = attributes.getProperty("cableLength")
        errorList = []
        if cableLength:
            if cableLength == "":
                errorList.append("Cable length is empty")
            if not isFloat(cableLength):
                errorList.append("Cable length must be an integer or floating point number")
            if len(cableLength) > 5:
                errorList.append("Cable length exceeds 5 characters (example max: 99.25 or 100.5 feet)")
        else:
            raise ValidationError("Cable length is a required property of IO_Cable entities")
        if errorList:
            errorsDict["cableLength"] = errorList

        # cable type (should be performed dynamically by the database)
        # cableType = attributes.getProperty("cableType")
        # errorList = []
        # if cableType:
        #     if not self.database.isValidIO_CableType(cableType):
        #         errorList.append(f"Not a valid cable type: {cableType}")
        # else:
        #     raise ValidationError("Cable type is a required property of IO_Cable entities")
        # if errorList:
        #     errorsDict["cableType"] = errorList

        ### OPTIONAL ###
        # cable version
        cableVersion = attributes.getProperty("cableVersion")
        if cableVersion:
            errorList = []
            if len(cableVersion) > 32:
                errorList.append("Cable version exceeds 32 characters")
            if errorList:
                errorsDict["cableVersion"] = errorList
    

    @staticmethod
    def validateEquipment(attributes: InventoryItemAttributes) -> dict[str, list]:
        errorsDict = {}
        
        ### REQUIRED ###
        # equipment type
        # equipmentType = attributes.getProperty("equipmentType")
        # errorList = []
        # if equipmentType:
        #     if not self.database.isValidEquipmentType(equipmentType):
        #         errorList.append(f"Not a valid equipment type: {equipmentType}")
        # else:
        #     raise ValidationError("Equipment type is a required property of Equipment entities")
        # if errorList:
        #     errorsDict["equipmentType"] = errorList

        ### OPTIONAL ###
        # description
        description = attributes.getProperty("description")
        if description:
            errorList = []
            if len(description) > 1000:
                errorList.append("Description exceeds 1,000 characters")
            if errorList:
                errorsDict["description"] = errorList

        # manufacturer
        manufacturer = attributes.getProperty("manufacturer")
        errorList = []
        if manufacturer:
            if len(manufacturer) > 45:
                errorList.append("Manufacturer exceeds 45 characters")
        else:
            raise ValidationError("Manufacturer is a required property of Device entities")
        if errorList:
            errorsDict["manufacturer"] = errorList

        return errorsDict
    

    # @staticmethod
    # def validate(attributes: InventoryItemAttributes) -> dict[str, list]:
    #     """ Validate attributes based on their key names; the disadvantage is that their cannot be duplicate key names (attribute names). """

    #     for key, value in attributes.getProperties().items():
    #         ...