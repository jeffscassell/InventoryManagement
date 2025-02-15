import datetime
from flask import Flask

from python_backend.extensions import db
from python_backend.databaseAbstract import Database
from python_backend.exceptions import (
    InvalidCredentialsError,
    NotFoundError,
    ValidationError
)
from python_backend.attributeValidator import AttributeValidator
from python_backend.apiFunctions import passwordsMatch, hashPassword
from python_backend.labTypes import ItemTypes, cableTypes, usbConnectors, AddressTypes
from python_backend.models import (
    User,
    Record,
    Item,
    Book,
    Device,
    Equipment,
    Cable,
    Author,
    Manufacturer,
    DeviceType,
    EquipmentType,
    Feature,
    Address,
    CableType,
    UsbConnector
)



class SqlAlchemyDatabase(Database):
    
    def initialize(self, app: Flask):
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.sqlite"
        db.init_app(app)
        
        with app.app_context():
            # db.drop_all()  # for use during development
            db.create_all()
            
            # unnecessary but lets us know early if there's a problem with any of the models
            # by attempting to use them all right away
            db.configure_mappers()
    
    
    def addSampleSeeds(self, app: Flask):
        adminUser = {
            "email": "tyler.durden@utsa.edu",
            "firstName": "Tyler",
            "lastName": "Durden",
            "phone": "2105551234",
            "password": "Apassword!1"
        }
        baseUser = {
            "email": "john.smith@utsa.edu",
            "firstName": "John",
            "lastName": "Smith",
            "phone": "(210) 555-1234",
            "password": "Apassword!1"
        }
        book = {
            "title": "A Book Title",
            "authors": ["Distinguished Author"],
            "isbn": "9780000000001",
            "edition": "1st",
            "year": "2024",
            "pageCount": "500"
        }
        device = {
            "name": "YI 1080p Home Camera",
            "model": "1080p",
            "version": "v1",
            "description": "A cheap Chinese camera.",
            "manufacturer": "YI",
            "type": "Camera",
            "features": ["Camera", "Wi-Fi 2.4 GHz"],
            "addresses": [{"type": "IPv4", "value": "192.168.0.1"}]
        }
        with app.app_context():
            self.addUser(adminUser)
            user = User.query.filter_by(email=adminUser["email"]).first()
            if user:
                self.updateUserAdmin(user.id, True)
            
            self.addUser(baseUser)
            self.addNewItems(ItemTypes.BOOK, 2, book)
            self.addNewItems(ItemTypes.DEVICE, 3, device)
    
    
    def _getNewInventorySerial(self) -> str:
        latest = Item.query.order_by(Item.inventory_serial.desc()).first()
        if latest:
            number = latest.inventory_serial.split("-")[1]
            number = int(number) + 1
            return "ICF-" + str(number)
        
        return "ICF-10000"
    
    #======
    # Users
    #======
    
    def attemptLogin(self, email: str, password: str) -> dict:
        user: User | None = User.query.filter_by(email=email).first()
        
        if not user:
            raise InvalidCredentialsError
        
        if not passwordsMatch(password, user.password_hash):
            raise InvalidCredentialsError
        
        user.login()
        db.session.commit()
        return user.getDictionary()
    
    
    def addUser(self, user: dict) -> None:
        validator = AttributeValidator(user)
        formatted = validator.validateAndFormatUser()
        
        passwordHash = hashPassword(formatted.pop("password"))
        
        newUser = User(**formatted, password_hash=passwordHash)
        db.session.add(newUser)
        db.session.commit()
    
    
    # def readUserByEmail(self, email: str) -> dict:
    #     user: User|None = User.query.filter_by(email=email).first()
    #     if not user:
    #         raise NotFoundError
        
    #     return user.getDictionary()
    
    
    def readUserById(self, id: int) -> dict:
        user: User|None = User.query.filter_by(id=id).first()
        
        if not user:
            raise NotFoundError
        
        return user.getDictionary()
    
    
    def readAllUsers(self) -> list[dict]:
        users: list[User] = User.query.all()
        
        userDictionaries = []
        for user in users:
            userDictionaries.append(user.getDictionary())
        
        return userDictionaries
    
    
    def updateUserAdmin(self, id: int, state: bool) -> None:
        user: User | None = User.query.filter_by(id=id).first()
        
        if not user:
            raise NotFoundError
        
        user.is_admin = state
        db.session.commit()
    
    
    def updateUserFreeze(self, id: int, state: bool) -> None:
        user: User | None = User.query.filter_by(id=id).first()
        
        if not user:
            raise NotFoundError
        
        user.is_frozen = state
        db.session.commit()
    
    
    def deleteUser(self, id: int) -> None:
        user: User|None = User.query.filter_by(id=id).first()
        
        if not user:
            raise NotFoundError
        
        user.softDelete()
        db.session.commit()
    
    #==========
    # Inventory
    #==========
    
    def addNewItems(self, itemType: str, quantity: int, properties: dict) -> list[str]:
        id: int
        
        properties.pop("quantity", None)  # todo remove
        
        # add new item first and get its specific item type's ID
        try:
            match itemType:
                case ItemTypes.BOOK:
                    id = self.__addBook(properties)
                case ItemTypes.DEVICE:
                    id = self.__addDevice(properties)
                case ItemTypes.EQUIPMENT:
                    id = self.__addEquipment(properties)
                case ItemTypes.CABLE:
                    id = self.__addCable(properties)
        except ValidationError:
            raise
        except Exception:
            raise Exception("Problem creating a definition model! "+
                "This needs a unique Exception class to be added")
        
        # create the instances of the item
        return self.addExistingItems(itemType, id, quantity)
    
    
    def __addBook(self, properties: dict) -> int:
        validator = AttributeValidator(properties)
        formatted = validator.validateAndFormatBook()
        authorList = formatted.pop("authors")
        
        authors: list[Author] = []
        for author in authorList:
            found = Author.query.filter_by(name=author).first()
            
            if not found:
                newAuthor = Author(name=author)
                db.session.add(newAuthor)
                authors.append(newAuthor)
            else:
                authors.append(found)
        
        book = Book(**formatted)
        book.authors = authors
        db.session.add(book)
        db.session.commit()
        return book.id

    
    def __addDevice(self, properties: dict) -> int:
        validator = AttributeValidator(properties)
        formatted = validator.validateAndFormatDevice()
        manufacturer = formatted.pop("manufacturer")
        type = formatted.pop("type")
        features = formatted.pop("features")
        addresses = formatted.pop("addresses")
        
        manufacturerObj = Manufacturer.query.filter_by(name=manufacturer).first()
        if not manufacturerObj:
            manufacturerObj = Manufacturer(name=manufacturer)
        
        typeObj = DeviceType.query.filter_by(name=type).first()
        if not typeObj:
            typeObj = DeviceType(name=type)
        
        featureObjs = []
        for feature in features:
            featureObj = Feature.query.filter_by(name=feature).first()
            if not featureObj:
                featureObj = Feature(name=feature)
            featureObjs.append(featureObj)
        
        device = Device(
            **formatted,
            manufacturer=manufacturerObj,
            type=typeObj,
            features=featureObjs
        )
        
        addressObjs = []
        for address in addresses:
            addressObj = Address.query.filter_by(type=address["type"], value=address["value"]).first()
            if not addressObj:
                addressObj = Address(type=address["type"], value=address["value"], device=device)
            addressObjs.append(addressObj)
        
        device.addresses = addressObjs
        db.session.add(device)
        db.session.commit()
        return device.id

    
    def __addEquipment(self, properties: dict) -> int:
        validator = AttributeValidator(properties)
        formatted = validator.validateAndFormatEquipment()
        manufacturer = formatted.pop("manufacturer")
        type = formatted.pop("type")
        features = formatted.pop("features")
        
        manufacturerObj = Manufacturer.query.filter_by(name=manufacturer).first()
        if not manufacturerObj:
            manufacturerObj = Manufacturer(name=manufacturer)
        
        typeObj = EquipmentType.query.filter_by(name=type).first()
        if not typeObj:
            typeObj = EquipmentType(name=type)
        
        featureObjs = []
        for feature in features:
            featureObj = Feature.query.filter_by(name=feature).first()
            if not featureObj:
                featureObj = Feature(name=feature)
            featureObjs.append(featureObj)
                
        
        equipment = Equipment(**formatted, manufacturer=manufacturerObj, type=typeObj, features=featureObjs)
        db.session.add(equipment)
        db.session.commit()
        return equipment.id

    
    def __addCable(self, properties: dict) -> int:
        validator = AttributeValidator(properties)
        formatted = validator.validateAndFormatCable()
        type = formatted.pop("type")
        usbA = formatted.pop("usb_connector_a")
        usbB = formatted.pop("usb_connector_b")
        
        typeObj = CableType.query.filter_by(name=type).first()
        if not typeObj:
            typeObj = CableType(name=type)
        
        usbAObj = None
        if usbA:
            usbAObj = UsbConnector.query.filter_by(name=usbA).first()
            if not usbAObj:
                usbAObj = UsbConnector(name=usbA)
        
        usbBObj = None
        if usbB:
            usbBObj = UsbConnector.query.filter_by(name=usbB).first()
            if not usbBObj:
                usbBObj = UsbConnector(name=usbB)
        
        if usbAObj:
            connectors = {"usb_connectors": [usbAObj, usbBObj]}
        else:
            connectors = {}
        
        cable = Cable(**formatted, type=typeObj, **connectors)
        db.session.add(cable)
        db.session.commit()
        return cable.id
    
    
    def addExistingItems(self, itemType: str, id: int, quantity: int) -> list[str]:
        idDict = {}
        
        match itemType:
            case ItemTypes.BOOK:
                idDict["book_id"] = id
            case ItemTypes.DEVICE:
                idDict["device_id"] = id
            case ItemTypes.EQUIPMENT:
                idDict["equipment_id"] = id
            case ItemTypes.CABLE:
                idDict["cable_id"] = id
                
        serials = []
        for _ in range(quantity):
            newSerial = self._getNewInventorySerial()
            item = Item(inventory_serial=newSerial, type=itemType, **idDict)
            db.session.add(item)
            db.session.commit()
            serials.append(newSerial)
        
        return serials
    
    
    def deleteItem(self, serial: str) -> None:
        item: Item|None = Item.query.filter_by(inventory_serial=serial).first()
        
        if not item:
            raise NotFoundError
        
        item.softDelete()
        db.session.commit()
        return
    
    
    def deleteAllItem(self, itemType: str, id: int) -> None:
        itemDefinition = None
        
        match itemType:
            case ItemTypes.BOOK:
                itemDefinition = Book.query.filter_by(id=id).first()
            case ItemTypes.DEVICE:
                itemDefinition = Device.query.filter_by(id=id).first()
            case ItemTypes.EQUIPMENT:
                itemDefinition = Equipment.query.filter_by(id=id).first()
            case ItemTypes.CABLE:
                itemDefinition = Cable.query.filter_by(id=id).first()
        
        instances = []
        if itemDefinition:
            instances: list[Item] = itemDefinition.instances.filter(Item.deleted_at == None).all()
        
        for instance in instances:
            instance.softDelete()
        
        db.session.commit()
        return
    
        
    def readItem(self, inventorySerial: str) -> dict[str, None|bool|str|list[str|dict[str, str]]]:
        item: Item|None = Item.query.filter_by(inventory_serial=inventorySerial).first()
        
        if not item:
            raise NotFoundError
        
        return item.getDictionary()
        
        
    def readAllItemsOfTypeById(self, itemType: str, id: int) -> list[dict[str, None|bool|str|list[str|dict[str, str]]]]:
        # get matching item definition
        definition = None
        match itemType:
            case ItemTypes.BOOK:
                definition = Book.query.filter_by(id=id).first()
            case ItemTypes.DEVICE:
                definition = Device.query.filter_by(id=id).first()
            case ItemTypes.EQUIPMENT:
                definition = Equipment.query.filter_by(id=id).first()
            case ItemTypes.CABLE:
                definition = Cable.query.filter_by(id=id).first()
        
        if not definition:
            return []
        
        instanceList: list[Item] = []
        
        # get instances of definition (that aren't soft deleted)
        instanceList = definition.instances.filter(Item.deleted_at == None).all()

        dictionaryList = []
        
        for instance in instanceList:
            dictionary = instance.getDictionary()

            for key, value in dictionary.copy().items():
                if value == None:
                    dictionary[key] = ""
            
            dictionaryList.append(dictionary)

        return dictionaryList
    
    
    def readAllItemGroupsByType(self, itemType: str) -> list[dict[str, None|bool|str|list[str|dict[str, str]]]]:
        # get all definitions of item type
        definitionList = None
        match itemType:
            case ItemTypes.BOOK:
                definitionList = Book.query.all()
            case ItemTypes.DEVICE:
                definitionList = Device.query.all()
            case ItemTypes.EQUIPMENT:
                definitionList = Equipment.query.all()
            case ItemTypes.CABLE:
                definitionList = Cable.query.all()
        
        if not definitionList:
            return []
        
        dictionaryList = []
        
        # iterate through definitions and get all instances
        for definition in definitionList:
            instances = definition.instances.filter(Item.deleted_at == None).all()
            
            groupDictionary = definition.getDictionary()
            groupDictionary["itemType"] = itemType
            groupDictionary["numTotal"] = str(len(instances))
            
            inventorySerials: list[str] = []
            numAvailable = 0
            
            # for each instance, aggregate the inventory serials and availability
            for instance in instances:
                inventorySerials.append(instance.inventory_serial)
            
                if instance.is_available:
                    numAvailable += 1
            
            groupDictionary["inventorySerials"] = inventorySerials
            groupDictionary["numAvailable"] = str(numAvailable)

            for key, value in groupDictionary.copy().items():
                if value == None:
                    groupDictionary[key] = ""

            dictionaryList.append(groupDictionary)
        
        return dictionaryList
    
    #========
    # Records
    #========
    
    def checkOut(self, inventorySerial: str, userId: int, daysDuration: int = 7) -> None:
        item = Item.query.filter_by(inventory_serial=inventorySerial).first()
        
        if not item:
            raise NotFoundError
        
        currentDatetime = datetime.datetime.now(datetime.timezone.utc)
        dueDatetime = currentDatetime + datetime.timedelta(days=daysDuration)
        item.current_holder_id = userId
        record = Record(
            item=item,
            user_id=userId,
            date_checked_out=currentDatetime,
            date_due=dueDatetime
        )
        db.session.add(record)
        db.session.commit()
        return

    
    def checkIn(self, inventorySerial: str) -> None:
        item = Item.query.filter_by(inventory_serial=inventorySerial).first()
        
        if not item:
            raise NotFoundError("Item not found")
        
        record = Record.query.filter_by(item=item, date_checked_in=None).first()
        
        if not record:
            raise NotFoundError("Record not found")
        
        record.checkIn()
        item.current_holder_id = None
        db.session.commit()
        return
    
    
    def readRecord(self, id: int) -> dict[str, None|str|datetime.datetime|int]:
        record: Record|None = Record.query.filter_by(id=id).first()
        
        if not record:
            raise NotFoundError
        
        return record.getDictionary()
        
        
    def readOpenRecordsOfUser(self, id: int) -> list[dict[str, None|str|datetime.datetime|int]]:
        # get user
        user = User.query.filter_by(id=id).first()
        
        if not user:
            raise NotFoundError
        
        # get records of user that are not checked in
        records = user.getOpenRecords()
        # for record in records:
        #     print(record.date_checked_out.isoformat())
        
        return [record.getDictionary() for record in records]
        
        
    def readAllRecordsOfUser(self, id: int) -> list[dict[str, None|str|datetime.datetime|int]]:
        # get user
        user = User.query.filter_by(id=id).first()
        
        if not user:
            raise NotFoundError
        
        # get records of user that are not checked in
        records = user.getAllRecords()
        
        return [record.getDictionary() for record in records]
        
        
    def readRecordsOverdueInNumDays(self, days: int) -> list[dict[str, None|str|datetime.datetime|int]]:
        records = Record.getOverdueInNumDays(days)
        # dictionaries = [record.getDictionary() for record in records]
        
        dictionaries = []
        for record in records:
            dictEntry = record.getDictionary()
            dictEntry["user"] = record.user.getDictionary()
            dictionaries.append(dictEntry)
            
        return dictionaries
    
    #=====
    # Misc
    #=====
    
    def readAuthors(self) -> list[str]:
        authors = Author.query.all()
        
        return [author.name for author in authors]
        
        
    def readManufacturers(self) -> list[str]:
        manufacturers = Manufacturer.query.all()
        
        return [manufacturer.name for manufacturer in manufacturers]
    
    
    def readEquipmentTypes(self) -> list[str]:
        types = EquipmentType.query.all()
        
        return [type.name for type in types]
        
        
    def readDeviceTypes(self) -> list[str]:
        types = DeviceType.query.all()
        
        return [type.name for type in types]
    
    
    def readCableTypes(self) -> list[str]:
        # not actually fetched from database because the frontend page does not support adding new types
        # (these are not expected to really ever change)
        return cableTypes
    
    
    def readUsbConnectors(self) -> list[str]:
        # not actually fetched from database because the frontend page does not support adding new types
        # (these are not expected to really ever change)
        return usbConnectors
        
        
    def readAddressTypes(self) -> list[str]:
        # not actually fetched from database because the frontend page does not support adding new types
        # (these are not expected to really ever change)
        return [member.value for member in AddressTypes]
        
        
    def readFeatures(self) -> list[str]:
        features = Feature.query.all()
        
        return [feature.name for feature in features]