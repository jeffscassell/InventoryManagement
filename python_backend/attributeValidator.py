import re

from python_backend.labTypes import AddressTypes
from python_backend.exceptions import ValidationError


class AttributeValidator():
    """ A helper class with methods for validating the attributes of individual
    types of inventory items, e.g., A Book's ISBN is the appropriate amount of digits. """

    attributes: dict
    errorsDict: dict[str, list[str]]
    
    # return this instead if you want to return a dict with ONLY attributes that
    # we're validating
    newAttributes: dict
    
    
    def __init__(self, attributes: dict):
        self.attributes = attributes
        self.errorsDict = {}
        self.newAttributes = {}
    
    
    def __checkForErrors(self):
        if self.errorsDict:
            exception = ValidationError(self.errorsDict)
            exception.errors = self.errorsDict
            raise exception


    def __validateProperty(
            self,
            property: str,
            newProperty: str = "",
            isRequired: bool = False,
            isInteger: bool = False,
            maxLength: int = 0,
            minLength: int = 0,
            exactLength: int = 0,
            regexPattern: re.Pattern | None = None
        ) -> bool:
        
        
        def processSingleAttribute(singleAttribute):
            if maxLength:
                if len(singleAttribute) > maxLength:
                    errorList.append(f"{property} length exceeds limit of {maxLength}")
            
            if minLength:
                if len(singleAttribute) < minLength:
                    errorList.append(f"{property} length does not meet minimum of {minLength}")
            
            if exactLength:
                if len(singleAttribute) != exactLength:
                    errorList.append(f"{property} length must be {exactLength}")    
        
            if regexPattern:
                if not regexPattern.fullmatch(singleAttribute):
                    errorList.append(f"{property} does not match regex criteria")
            
            if isInteger:
                if isinstance(singleAttribute, str):
                    if not singleAttribute.isdecimal():
                        errorList.append(f"{property} must be an integer")
                    else:
                        self.attributes[property] = int(singleAttribute)
                elif not isinstance(property, int):
                    errorList.append(f"{property} must be an integer")
        
        
        attribute = self.attributes.get(property)
        if newProperty:
            self.attributes[newProperty] = self.attributes.pop(property)
            property = newProperty
            
        errorList = []
        if attribute:
            if isinstance(attribute, list):
                for item in attribute:
                    processSingleAttribute(item)
            else:
                processSingleAttribute(attribute)
        else:
            if isRequired:
                errorList.append(f"{property} is a required property")
        
        if errorList:
            self.errorsDict[property] = errorList
            return False
        else:
            self.newAttributes[property] = attribute
            return True
        
    
    
    def validateAndFormatBook(self) -> dict:

        def formatIsbn10(isbn: str) -> str:
            """ Add dashes to a valid ISBN-10 string. """
            return f"{isbn[:1]}-{isbn[1:4]}-{isbn[4:9]}-{isbn[9]}"
        
        def formatIsbn13(isbn: str) -> str:
            """ Add dashes to a valid ISBN-13 string. """
            return f"{isbn[:3]}-{isbn[3:6]}-{isbn[6:9]}-{isbn[9:12]}-{isbn[12]}"

        #=========
        # REQUIRED
        #=========
        
        self.__validateProperty("title", isRequired=True, maxLength=50)
        self.__validateProperty("authors", isRequired=True, maxLength=50)
        
        # ISBN requires a lot of extra processing so it's not worth it trying to
        # incorporate all this extra logic into the main validation method generically
        
        isbn: str = self.attributes.get("isbn", "")
        errorList = []
        if isbn:
            isbn = isbn.replace("-", "").replace(" ", "")
            isbn10PatternWithoutSeparation = re.compile(r'\b\d{9}[\dX]\b')
            isbn13PatternWithoutSeparation = re.compile(r'\b97[89]\d{10}\b')

            if isbn10PatternWithoutSeparation.fullmatch(isbn):
                self.attributes["isbn"] = formatIsbn10(isbn)
            elif isbn13PatternWithoutSeparation.fullmatch(isbn):
                self.attributes["isbn"] = formatIsbn13(isbn)
            else:
                errorList.append("Not a valid ISBN")
        else:
            errorList.append("ISBN is a required property of Book entities")
        if errorList:
            self.errorsDict["isbn"] = errorList

        #=========
        # OPTIONAL
        #=========
        
        self.__validateProperty("edition", maxLength=25)
        self.__validateProperty("year", isInteger=True, exactLength=4)
        self.__validateProperty("pageCount", newProperty="page_count", isInteger=True, maxLength=4)

        self.__checkForErrors()
        return self.attributes
    
    
    def validateAndFormatDevice(self) -> dict:
        #=========
        # REQUIRED
        #=========
        
        self.__validateProperty("name", isRequired=True, maxLength=50)
        self.__validateProperty("type", isRequired=True, maxLength=25)
        self.__validateProperty("manufacturer", isRequired=True, maxLength=25)

        #=========
        # OPTIONAL
        #=========
        
        self.__validateProperty("description", maxLength=1000)
        self.__validateProperty("features", maxLength=25)
        self.__validateProperty("model", maxLength=25)
        self.__validateProperty("version", maxLength=25)
        
        # todo add validation for addresses
        # addresses: list[dict[str, str]] = attributes.get("addresses", [])
        
        # if (len(addresses) > 5):
        #     errorsDict["addresses"] = ["A device may only contain up to 5 addresses"]
        
        # for address in addresses:
        #     addressType = address.get("type")
            
        #     match addressType:
        #         case AddressTypes.IPV4:
        #             ipv4 = address.get("value")
        #             if ipv4:
        #                 errorList = []
        #                 ipv4Pattern = re.compile(
        #                     r'\b(?:(?:2[0-5]{2}|1\d{2}|[1-9]?\d)\.){3}(?:2[0-5]{2}|1\d{2}|[1-9]?\d)\b'
        #                 )
        #                 if not ipv4Pattern.fullmatch(ipv4):
        #                     errorList.append("Not a valid IPv4 address")
        #                 if errorList:
        #                     errorsDict["ipv4"] = errorList

        #         case AddressTypes.IPV6:
        #             ipv6 = address.get("value")
        #             if ipv6:
        #                 errorList = []
        #                 ipv6Pattern = re.compile(
        #                     r'('
        #                     r'([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}|'  # 1:2:3:4:5:6:7:8
        #                     r'([0-9a-fA-F]{1,4}:){1,7}:|'  # 1:: up to 7::
        #                     r'([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|'  # 1::8, 1:2:3:4:5:6::8
        #                     r'([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}|'  # 1::7:8, 1:2:3:4:5::7:8
        #                     r'([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}|'  # 1::6:7:8, 1:2:3:4::6:7:8
        #                     r'([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}|'  # 1::5:6:7:8, 1:2:3::5:6:7:8
        #                     r'([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}|'  # 1::4:5:6:7:8, 1:2::4:5:6:7:8
        #                     r'[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})|'  # 1::3:4:5:6:7:8, 1::2:3:4:5:6:7:8
        #                     r':((:[0-9a-fA-F]{1,4}){1,7}|:)|'  # ::2:3:4:5:6:7:8, ::
        #                     r'fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}|'  # fe80::7:8%eth0, fe80::7:8%1 (link-local IPv6 addresses with zone index)
        #                     r'::(ffff(:0{1,4}){0,1}:){0,1}'
        #                     r'((25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])\.){3,3}'
        #                     r'(25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])|'  # ::255.255.255.255, ::ffff:255.255.255.255, ::ffff:0:255.255.255.255
        #                     r'([0-9a-fA-F]{1,4}:){1,4}:'
        #                     r'((25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])\.){3,3}'
        #                     r'(25[0-5]|(2[0-4]|1{0,1}[0-9]){0,1}[0-9])'  # 2001:db8:3:4::192.0.2.33, 64:ff9b::192.0.2.33
        #                     r')'
        #                 )
        #                 if not ipv6Pattern.fullmatch(ipv6):
        #                     errorList.append("Not a valid IPv6 address")
        #                 if errorList:
        #                     errorsDict["ipv6"] = errorList
                
        #         case AddressTypes.MAC:
        #             mac = address.get("value")
        #             if mac:
        #                 errorList = []
        #                 macPattern = re.compile(
        #                     r'\b([0-9A-Fa-f]{2}([-:])(?:[0-9A-Fa-f]{2}\2){4}[0-9A-Fa-f]{2})\b|\b([0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4})\b'
        #                 )
        #                 if not macPattern.fullmatch(mac):
        #                     errorList.append("Not a valid MAC address")
        #                 if errorList:
        #                     errorsDict["mac"] = errorList

        self.__checkForErrors()
        return self.attributes
    
    
    def validateAndFormatEquipment(self) -> dict:
        #=========
        # REQUIRED
        #=========
        
        self.__validateProperty("name", isRequired=True, maxLength=50)
        self.__validateProperty("type", isRequired=True, maxLength=25)

        #=========
        # OPTIONAL
        #=========
        
        self.__validateProperty("description", maxLength=1000)
        self.__validateProperty("manufacturer", maxLength=25)

        self.__checkForErrors()
        return self.attributes
    
    
    def validateAndFormatCable(self) -> dict:
        #=========
        # REQUIRED
        #=========
        
        self.__validateProperty("length", newProperty="length_inches", isRequired=True, isInteger=True, maxLength=3)
        self.__validateProperty("type", isRequired=True, maxLength=25)

        #=========
        # OPTIONAL
        #=========
        
        self.__validateProperty("version", maxLength=25)
        self.__validateProperty("usbConnectorA", newProperty="usb_connector_a", maxLength=25)
        self.__validateProperty("usbConnectorB", newProperty="usb_connector_b", maxLength=25)
        self.__validateProperty("outputVolts", newProperty="output_volts", isInteger=True)
        self.__validateProperty("outputMilliamps", newProperty="output_milliamps", isInteger=True)
        self.__validateProperty("description", maxLength=1000)
        
        self.__checkForErrors()
        return self.attributes
    
    
    def validateAndFormatUser(self) -> dict:
        
        def formatPhone(phone: str) -> str:
            return f"({phone[:3]}) {phone[3:6]}-{phone[6:]}"
            
        # Required
        emailPattern = re.compile(r"^[a-zA-Z' -]{2,18}\.[a-zA-Z' -]{2,18}@(my\.)?utsa\.edu$")
        self.__validateProperty("email", isRequired=True, maxLength=50, regexPattern=emailPattern)
        self.__validateProperty("firstName", newProperty="first_name", isRequired=True, maxLength=18)
        self.__validateProperty("lastName", newProperty="last_name", isRequired=True, maxLength=18)
        
        passwordPattern = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$!%*?&])[A-Za-z\d@#$!%*?&]{10,}$")
        self.__validateProperty("password", isRequired=True, regexPattern=passwordPattern)
        
        # Optional
        phone: str = self.attributes.get("phone", "")
        phone = phone.replace("-", "")\
            .replace(" ", "")\
            .replace("(", "")\
            .replace(")", "")\
            .replace(".", "")
        self.attributes["phone"] = phone
        if self.__validateProperty("phone", exactLength=10):
            self.attributes["phone"] = formatPhone(phone)
            self.newAttributes["phone"] = formatPhone(phone)
        
        self.__validateProperty("isAdmin", newProperty="is_admin")
        self.__validateProperty("isFrozen", newProperty="is_frozen")

        self.__checkForErrors()
        return self.attributes

    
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
    def validateCable(attributes: dict) -> dict[str, list]:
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