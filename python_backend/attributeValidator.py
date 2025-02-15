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
        """
        Check if there are currently any validation errors. If so, raise ValidationError
        exception and attach the errors dictionary to the "errors" attribute of the exception.
        """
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
        
        # attempt to get the value of the property
        value = self.attributes.get(property, None)
        
        # if a new property name is specified, remove the old one and use the new one
        if newProperty:
            self.attributes[newProperty] = self.attributes.pop(property, None)
            property = newProperty
            
        errorList = []
        
        # if there is a value for the property, process it
        if value:
            if isinstance(value, list):
                for item in value:
                    processSingleAttribute(item)
            else:
                processSingleAttribute(value)
        else:
            # turn empty strings explicitly into None to play nice with the database
            value = None

            if isRequired:
                errorList.append(f"{property} is a required property")
        
        # if any errors were reported, add them to the errors dictionary
        if errorList:
            self.errorsDict[property] = errorList
            return False
        
        # optional use, but created in case it's needed in the future
        self.newAttributes[property] = value
        return True
        
    
    
    def validateAndFormatBook(self) -> dict[str, list[str] | str | int]:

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

        #=========
        # OPTIONAL
        #=========
        
        # ISBN requires a lot of extra processing so it's not worth it trying to
        # incorporate all this extra logic into the main validation method generically
        
        isbn: str | None = self.attributes.get("isbn", None)
        errorList = []
        if isbn:
            isbn = isbn.replace("-", "").replace(" ", "")
            isbn10PatternWithoutSeparation = re.compile(r'\b\d{9}[\dX]\b')
            isbn13PatternWithoutSeparation = re.compile(r'\b97[89]\d{10}\b')

            if isbn10PatternWithoutSeparation.fullmatch(isbn):
                isbn = formatIsbn10(isbn)
            elif isbn13PatternWithoutSeparation.fullmatch(isbn):
                isbn = formatIsbn13(isbn)
            else: 
                errorList.append("Not a valid ISBN")
        else:
            isbn = None

        if errorList:
            self.errorsDict["isbn"] = errorList
        
        self.attributes["isbn"] = isbn
        self.newAttributes["isbn"] = isbn
        
        self.__validateProperty("localBookNumber", newProperty="local_book_number", exactLength=4, isInteger=True)
        self.__validateProperty("edition", maxLength=25)
        self.__validateProperty("year", isInteger=True, exactLength=4)
        self.__validateProperty("pageCount", newProperty="page_count", isInteger=True, maxLength=4)
        
        # books require EITHER an ISBN or a Local Book Number
        if not self.attributes.get("isbn") and not self.attributes.get("local_book_number"):
            self.errorsDict["identifier"] = ["Either ISBN or Local Book Number is required"]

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
        phone: str | None = self.attributes.get("phone", None)
        if phone:
            phone = phone.replace("-", "")\
                .replace(" ", "")\
                .replace("(", "")\
                .replace(")", "")\
                .replace(".", "")
            if len(phone) == 10:
                phone = formatPhone(phone)
            else:
                self.errorsDict["phone"] = ["Phone number must be 10 digits"]
                phone = None
        else:
            phone = None
            
        self.attributes["phone"] = phone
        self.newAttributes["phone"] = phone

        self.__checkForErrors()
        return self.attributes


    @staticmethod
    def _capitalizeAsTitle(title: str) -> str:
        """ Capitalize any passed string with title formatting. """

        articles = ["a", "an", "the"]
        coordConjunctions = ["for", "and", "but", "yet", "or", "nor", "if", "vs"]
        prepositions = ["as", "at", "by", "of", "to", "on", "off", "with", "without", "in", "per", "via"]
        lowercaseList = articles + coordConjunctions + prepositions

        wordList = title.split()
        numberOfWords = len(wordList)

        # Uppercase first and last words in title
        if numberOfWords > 0:
            if numberOfWords == 1:  # Prevents doing extra work if the title is only a single word
                wordList[0] = wordList[0][:1].upper() + wordList[0][1:]
            else:
                wordList[0] = wordList[0][:1].upper() + wordList[0][1:]
                wordList[-1] = wordList[-1][:1].upper() + wordList[-1][1:]
        
        # Lowercase or uppercase relevant words in title
        i = 1  # Skips the first word in the title
        if numberOfWords > 2:
            for _ in range(numberOfWords - 2):  # Skips the last word in the title and accounts for off-by-one
                if wordList[i].lower() in lowercaseList:
                    wordList[i] = wordList[i].lower()
                else:
                    wordList[i] = wordList[i][:1].upper() + wordList[i][1:]
                i += 1

        return " ".join(wordList)