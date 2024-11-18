import re

from python_backend.labTypes import AddressTypes


class AttributeValidator():
    """ A helper class with static methods for validating the attributes of individual
    types of inventory items, e.g., A Book's ISBN is the appropriate amount of digits. """

    # database: Database
    

    # def __init__(self, database: Database) -> None:
    #     self.database = database


    @staticmethod
    def validateBook(attributes: dict) -> dict[str, list]:

        def formatIsbn10(isbn: str) -> str:
            """ Add dashes to a valid ISBN-10 string. """
            return f"{isbn[:1]}-{isbn[1:4]}-{isbn[4:9]}-{isbn[9]}"
        
        def formatIsbn13(isbn: str) -> str:
            """ Add dashes to a valid ISBN-13 string. """
            return f"{isbn[:3]}-{isbn[3:4]}-{isbn[4:7]}-{isbn[7:12]}-{isbn[12]}"

        errorsDict = {}

        #=========
        # REQUIRED
        #=========
        
        # title
        title = attributes.get("title")
        errorList = []
        if title:  # necessary so that length comparisons don't raise an exception
            if len(title) > 45:
                errorList.append("Title length exceeds 45 characters")
        else:
            errorList.append("Title is a required property for Book entities")
        if errorList:
            errorsDict["title"] = errorList

        # author
        authors: list[str] = attributes.get("authors", [""])
        errorList = []
        
        if (len(authors) == 0):
            errorList.append("Authors is a required property of Book entities")
            
        for author in authors:
            if len(author) > 45:
                errorList.append(f"Author exceeds 45 characters")
                break
                
        if errorList:
            errorsDict["author"] = errorList

        # ISBN
        isbn: str = attributes.get("isbn", "")
        errorList = []
        if isbn:
            isbn = isbn.replace("-", "")
            isbn = isbn.replace(" ", "")
            # isbn10Pattern = re.compile(r'\b(\d{1,5}[- ]?)?(\d{1,7}[- ]?)?(\d{1,7}[- ]?)?[\dX]\b')
            # isbn13Pattern = re.compile(r'\b(97[89][- ]?)?(\d{1,5}[- ]?)?(\d{1,7}[- ]?)?(\d{1,7}[- ]?)?\d\b')
            isbn10PatternWithoutSeparation = re.compile(r'\b\d{9}[\dX]\b')
            isbn13PatternWithoutSeparation = re.compile(r'\b97[89]\d{10}\b')
            # isbn10PatternWithSpaces = re.compile(r'\b\d{1,5} \d{1,7} \d{1,7} [\dX]\b')
            # isbn13PatternWithSpaces = re.compile(r'\b97[89] \d{1,5} \d{1,7} \d{1,7} \d\b')

            if isbn10PatternWithoutSeparation.fullmatch(isbn):
                attributes["isbn"] = formatIsbn10(isbn)
            elif isbn13PatternWithoutSeparation.fullmatch(isbn):
                attributes["isbn"] = formatIsbn13(isbn)
            else:
                errorList.append("Not a valid ISBN")
        else:
            errorList.append("ISBN is a required property of Book entities")
        if errorList:
            errorsDict["isbn"] = errorList

        #=========
        # OPTIONAL
        #=========
        
        # book edition
        edition = attributes.get("edition")
        if edition:
            errorList = []
            if len(edition) > 45:
                errorList.append("Book edition exceeds 45 characters")
            if errorList:
                errorsDict["edition"] = errorList

        # publish year
        publishYear: str = attributes.get("publishYear", "")
        if publishYear:
            errorList = []
            if not publishYear.isdecimal():
                errorList.append("Publish year must only be numbers")
            if len(publishYear) != 4:
                errorList.append("Publish year must be 4 characters")
            if errorList:
                errorsDict["publishYear"] = errorList

        # page count
        pageCount: str = attributes.get("pageCount", "")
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
    def validateDevice(attributes: dict) -> dict[str, list]:
        errorsDict = {}

        #=========
        # REQUIRED
        #=========
        
        # device type -- does not need much validation because it is populated from the database
        deviceType = attributes.get("type")
        errorList = []
        if deviceType:
            if len(deviceType) > 45:
                errorList.append("Device type exceeds 45 characters")
            # if not self.database.isValidDeviceType(deviceType):
            #     errorList.append(f"Not a valid device type: {deviceType}")
        else:
            errorList.append("Device type is a required property of Device entities")
        if errorList:
            errorsDict["deviceType"] = errorList

        # manufacturer
        manufacturer = attributes.get("manufacturer")
        errorList = []
        if manufacturer:
            if len(manufacturer) > 45:
                errorList.append("Manufacturer exceeds 45 characters")
        else:
            errorList.append("Manufacturer is a required property of Device entities")
        if errorList:
            errorsDict["manufacturer"] = errorList

        #=========
        # OPTIONAL
        #=========
        
        # features
        features: list[str] = attributes.get("features", [])
        
        for feature in features:
            if (len(feature) > 25):
                errorsDict["features"] = ["Feature name is longer than 25 characters"]
                break
        
        # model
        model = attributes.get("model")
        if model:
            errorList = []
            if len(model) > 45:
                errorList.append("Model exceeds 45 characters")
            if errorList:
                errorsDict["model"] = errorList

        # model year
        modelYear: str = attributes.get("modelYear", "")
        if modelYear:
            errorList = []
            if not modelYear.isdecimal():
                errorList.append("Model year must be numbers")
            if len(modelYear) != 4:
                errorList.append("Model year must be 4 characters")
            if errorList:
                errorsDict["modelYear"] = errorList

        # version
        version = attributes.get("version")
        if version:
            errorList = []
            if len(version) > 32:
                errorList.append("Version exceeds 32 characters")
            if errorList:
                errorsDict["version"] = errorList

        # serial number -- should we remove?
        # serialNumber = attributes.get("serialNumber")
        # if serialNumber:
        #     errorList = []
        #     if len(serialNumber) > 32:
        #         errorList.append("Serial number exceeds 32 characters")
        #     if errorList:
        #         errorsDict["serialNumber"] = errorList
        
        # addresses
        addresses: list[dict[str, str]] = attributes.get("addresses", [])
        
        if (len(addresses) > 5):
            errorsDict["addresses"] = ["A device may only contain up to 5 addresses"]
        
        for address in addresses:
            addressType = address.get("type")
            
            match addressType:
                case AddressTypes.IPV4:
                    ipv4 = address.get("value")
                    if ipv4:
                        errorList = []
                        ipv4Pattern = re.compile(
                            r'\b(?:(?:2[0-5]{2}|1\d{2}|[1-9]?\d)\.){3}(?:2[0-5]{2}|1\d{2}|[1-9]?\d)\b'
                        )
                        if not ipv4Pattern.fullmatch(ipv4):
                            errorList.append("Not a valid IPv4 address")
                        if errorList:
                            errorsDict["ipv4"] = errorList

                case AddressTypes.IPV6:
                    ipv6 = address.get("value")
                    if ipv6:
                        errorList = []
                        ipv6Pattern = re.compile(
                            r'('
                            r'([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}|'  # 1:2:3:4:5:6:7:8
                            r'([0-9a-fA-F]{1,4}:){1,7}:|'  # 1:: up to 7::
                            r'([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|'  # 1::8, 1:2:3:4:5:6::8
                            r'([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}|'  # 1::7:8, 1:2:3:4:5::7:8
                            r'([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}|'  # 1::6:7:8, 1:2:3:4::6:7:8
                            r'([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}|'  # 1::5:6:7:8, 1:2:3::5:6:7:8
                            r'([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}|'  # 1::4:5:6:7:8, 1:2::4:5:6:7:8
                            r'[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})|'  # 1::3:4:5:6:7:8, 1::2:3:4:5:6:7:8
                            r':((:[0-9a-fA-F]{1,4}){1,7}|:)|'  # ::2:3:4:5:6:7:8, ::
                            r'fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}|'  # fe80::7:8%eth0, fe80::7:8%1 (link-local IPv6 addresses with zone index)
                            r'::(ffff(:0{1,4}){0,1}:){0,1}'
                            r'((25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])\.){3,3}'
                            r'(25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])|'  # ::255.255.255.255, ::ffff:255.255.255.255, ::ffff:0:255.255.255.255
                            r'([0-9a-fA-F]{1,4}:){1,4}:'
                            r'((25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])\.){3,3}'
                            r'(25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])'  # 2001:db8:3:4::192.0.2.33, 64:ff9b::192.0.2.33
                            r')'
                        )
                        if not ipv6Pattern.fullmatch(ipv6):
                            errorList.append("Not a valid IPv6 address")
                        if errorList:
                            errorsDict["ipv6"] = errorList
                
                case AddressTypes.MAC:
                    mac = address.get("value")
                    if mac:
                        errorList = []
                        macPattern = re.compile(
                            r'\b([0-9A-Fa-f]{2}([-:])(?:[0-9A-Fa-f]{2}\2){4}[0-9A-Fa-f]{2})\b|\b([0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4})\b'
                        )
                        if not macPattern.fullmatch(mac):
                            errorList.append("Not a valid MAC address")
                        if errorList:
                            errorsDict["mac"] = errorList

        return errorsDict
    

    @staticmethod
    def validateIO_Cable(attributes: dict) -> dict[str, list]:
        errorsDict = {}

        #=========
        # REQUIRED
        #=========
        
        # cable length in inches
        cableLength: str = attributes.get("cableLength", "")
        errorList = []
        if cableLength:
            if not cableLength.isdecimal():
                errorList.append("Cable length must be an integer (only decimal numbers)")
            if len(cableLength) > 3:
                errorList.append("Cable length exceeds 3 digits (example max: 999 inches)")
        else:
            errorList.append("Cable length is a required property of IO_Cable entities")
        if errorList:
            errorsDict["cableLength"] = errorList

        # cable type (should be performed dynamically by the database)
        cableType = attributes.get("cableType")
        errorList = []
        if cableType:
            # if not self.database.isValidIO_CableType(cableType):
            #     errorList.append(f"Not a valid cable type: {cableType}")
            if len(cableType) > 45:
                errorList.append("Cable type exceeds 45 characters")
        else:
            errorList.append("Cable type is a required property of IO_Cable entities")
        if errorList:
            errorsDict["cableType"] = errorList

        #=========
        # OPTIONAL
        #=========
        
        # cable version
        cableVersion = attributes.get("cableVersion")
        if cableVersion:
            errorList = []
            if len(cableVersion) > 32:
                errorList.append("Cable version exceeds 32 characters")
            if errorList:
                errorsDict["cableVersion"] = errorList

        return errorsDict
    

    @staticmethod
    def validateEquipment(attributes: dict) -> dict[str, list]:
        errorsDict = {}

        #=========
        # REQUIRED
        #=========
        
        # equipment type
        equipmentType = attributes.get("equipmentType")
        errorList = []
        if equipmentType:
            if len(equipmentType) > 45:
                errorList.append("Equipment type exceeds 45 characters")
            # if not self.database.isValidEquipmentType(equipmentType):
            #     errorList.append(f"Not a valid equipment type: {equipmentType}")
        else:
            errorList.append("Equipment type is a required property of Equipment entities")
        if errorList:
            errorsDict["equipmentType"] = errorList

        #=========
        # OPTIONAL
        #=========
        
        # description
        description = attributes.get("description")
        if description:
            errorList = []
            if len(description) > 1000:
                errorList.append("Description exceeds 1,000 characters")
            if errorList:
                errorsDict["description"] = errorList

        # manufacturer
        manufacturer = attributes.get("manufacturer")
        if manufacturer:
            errorList = []
            if len(manufacturer) > 45:
                errorList.append("Manufacturer exceeds 45 characters")
        if errorList:
            errorsDict["manufacturer"] = errorList

        return errorsDict
    

    # @staticmethod
    # def validate(attributes: InventoryItemAttributes) -> dict[str, list]:
    #     """ Validate attributes based on their key names; the disadvantage is that their cannot be duplicate key names (attribute names; e.g., version). """

    #     for key, value in attributes.getProperties().items():
    #         ...