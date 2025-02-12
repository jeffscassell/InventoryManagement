import datetime

from python_backend.extensions import db
from python_backend.labTypes import ItemTypes



class Record(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date_checked_out = db.Column(db.DateTime, nullable=False)
    date_due = db.Column(db.DateTime, nullable=False)
    date_checked_in = db.Column(db.DateTime, nullable=True)
    
    # the "many" side of the one-to-many relationship
    user_id = db.Column(db.Integer, db.ForeignKey("user.id", name="fk_record_user"), nullable=False)
    user = db.relationship("User", back_populates="records", lazy="select")
    
    item_id = db.Column(db.Integer, db.ForeignKey("item.id", name="fk_record_item"), nullable=False)
    item = db.relationship("Item", back_populates="records", lazy="select")
    
    def __formatDatetime(self, obj: datetime.datetime) -> str:
        obj = obj.replace(tzinfo=datetime.timezone.utc)
        return obj.isoformat()
    
    def getDaysRemaining(self) -> int | None:
        if self.date_checked_in:
            return None
        
        dueDate = self.date_due.replace(tzinfo=datetime.timezone.utc)
        return (dueDate - datetime.datetime.now(datetime.timezone.utc)).days
    
    def checkIn(self) -> None:
        self.date_checked_in = datetime.datetime.now(datetime.timezone.utc)
        return
    
    def getDictionary(self) -> dict:
        return {
            "id": str(self.id),
            "userId": str(self.user_id),
            "name": self.item.getDisplayName(),
            "inventorySerial": self.item.inventory_serial,
            "itemType": self.item.type,
            "dateCheckedOut": self.__formatDatetime(self.date_checked_out),
            "dateDue": self.__formatDatetime(self.date_due),
            "dateCheckedIn": self.__formatDatetime(self.date_checked_in) \
                if self.date_checked_in else None,
            "daysRemaining": self.getDaysRemaining()
        }
    
    @classmethod
    def getOverdueInNumDays(cls, days: int) -> list:
        openRecords = cls.query.filter_by(date_checked_in=None).all()
        returnRecords = []
        
        for record in openRecords:
            if record.getDaysRemaining() <= days:
                returnRecords.append(record)
        
        return returnRecords


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(50), nullable=False)
    first_name = db.Column(db.String(20), nullable=False)
    last_name = db.Column(db.String(20), nullable=False)
    password_hash = db.Column(db.String(64), nullable=False)
    phone = db.Column(db.String(14), nullable=True)
    is_admin = db.Column(db.Boolean, nullable=False, default=False)
    is_frozen = db.Column(db.Boolean, nullable=False, default=False)
    last_login = db.Column(db.DateTime, nullable=True)
    deleted_at = db.Column(db.DateTime, nullable=True)

    # the "one" side of a one-to-many relationship
    records = db.relationship("Record", back_populates="user", lazy="dynamic")
    checked_out_items = db.relationship("Item", back_populates="current_holder", lazy="dynamic")
    
    __table_args__ = (
        db.UniqueConstraint("email", name="uq_user_email"),
    )
    
    def getDictionary(self) -> dict:
        return {
            "id": str(self.id),
            "email": self.email,
            "firstName": self.first_name,
            "lastName": self.last_name,
            "records": self.records.count(),
            "phone": self.phone,
            "isAdmin": self.is_admin,
            "isFrozen": self.is_frozen
        }
        
    def softDelete(self):
        self.deleted_at = datetime.datetime.now(datetime.timezone.utc)
    
    def getOpenRecords(self) -> list:
        return Record.query.filter_by(user_id=self.id, date_checked_in=None).all()
    
    def getAllRecords(self) -> list:
        return Record.query.filter_by(user_id=self.id).all()
    
    def login(self):
        self.last_login = datetime.datetime.now(datetime.timezone.utc)


book_author = db.Table(
    "book_author",
    db.Column("book_id", db.Integer, db.ForeignKey("book.id", name="fk_book_author_book")),
    db.Column("author_id", db.Integer, db.ForeignKey("author.id", name="fk_book_author_author")),
)


class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50), nullable=False)
    isbn = db.Column(db.String(25), nullable=True)
    local_book_number = db.Column(db.Integer, nullable=True)
    edition = db.Column(db.String(25), nullable=True)
    year = db.Column(db.Integer, nullable=True)
    page_count = db.Column(db.Integer, nullable=True)
    
    __table_args__ = (
        db.UniqueConstraint("local_book_number", name="uq_book_local_number"),
        db.UniqueConstraint("isbn", name="uq_book_isbn"),
    )
    
    authors = db.relationship(
        "Author",
        secondary=book_author,
        back_populates="books",
        lazy="dynamic"
    )
    instances = db.relationship("Item", back_populates="book", lazy="dynamic")
    
    def __getAuthors(self) -> list[str]:
        # more verbose, but clearer version
        
        # authors: list[Author] = self.authors.all()
        # authorList = []
        # for author in authors:
        #     authorList.append(author.name)
        # return authorList
        
        return [author.name for author in self.authors.all()]
    
    def getDictionary(self) -> dict:
        return {
            "id": str(self.id),
            "title": self.title,
            "authors": self.__getAuthors(),
            "isbn": self.isbn,
            "localBookNumber": self.local_book_number,
            "edition": self.edition,
            "year": str(self.year),
            "pageCount": str(self.page_count)
        }
    
    def getDisplayName(self) -> str:
        return self.title


class Author(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    
    __table_args__ = (
        db.UniqueConstraint("name", name="uq_author_name"),
    )
    
    books = db.relationship(
        "Book",
        secondary=book_author,
        back_populates="authors",
        lazy="dynamic"
    )


class Manufacturer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False)
    
    __table_args__ = (
        db.UniqueConstraint("name", name="uq_manufacturer_name"),
    )
    
    devices = db.relationship("Device", back_populates="manufacturer", lazy="dynamic")
    equipment = db.relationship("Equipment", back_populates="manufacturer", lazy="dynamic")


device_feature = db.Table(
    "device_feature",
    db.Column("device_id", db.Integer, db.ForeignKey("device.id", name="fk_device_feature_device")),
    db.Column("feature_id", db.Integer, db.ForeignKey("feature.id", name="fk_device_feature_feature")),
)


class Device(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    model = db.Column(db.String(25), nullable=True)
    version = db.Column(db.String(25), nullable=True)
    description = db.Column(db.Text, nullable=True)
    
    type_id = db.Column(db.Integer, db.ForeignKey("device_type.id", name="fk_device_type"), nullable=False)
    type = db.relationship("DeviceType", back_populates="devices", lazy="joined")
    
    manufacturer_id = db.Column(db.Integer, db.ForeignKey("manufacturer.id", name="fk_device_manufacturer"), nullable=False)
    manufacturer = db.relationship("Manufacturer", back_populates="devices", lazy="joined")
    
    features = db.relationship(
        "Feature",
        secondary=device_feature,
        back_populates="devices",
        lazy="dynamic"
    )
    addresses = db.relationship("Address", back_populates="device", lazy="dynamic")
    instances = db.relationship("Item", back_populates="device", lazy="dynamic")
    
    def __getFeatures(self) -> list[str]:
        return [feature.name for feature in self.features.all()]
    
    def __getAddresses(self) -> list[dict]:
        return [{"type": address.type, "value": address.value} \
            for address in self.addresses.all()]
    
    def getDictionary(self) -> dict:
        return {
            "id": str(self.id),
            "name": self.name,
            "model": self.model,
            "version": self.version,
            "type": self.type.name,
            "description": self.description,
            "manufacturer": self.manufacturer.name,
            "features": self.__getFeatures(),
            "addresses": self.__getAddresses()
        }
    
    def getDisplayName(self) -> str:
        return self.name


class DeviceType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False)
    
    __table_args__ = (
        db.UniqueConstraint("name", name="uq_device_type_name"),
    )
    
    devices = db.relationship(
        "Device",
        back_populates="type",
        lazy="dynamic"
    )


class Address(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(25), nullable=False)
    value = db.Column(db.String(50), nullable=False)
    
    device_id = db.Column(db.Integer, db.ForeignKey("device.id", name="fk_address_device"), nullable=False)
    device = db.relationship("Device", back_populates="addresses")


equipment_feature = db.Table(
    "equipment_feature",
    db.Column("equipment_id", db.Integer, db.ForeignKey("equipment.id", name="fk_equipment_feature_equipment")),
    db.Column("feature_id", db.Integer, db.ForeignKey("feature.id", name="fk_equipment_feature_feature")),
)


class Equipment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=True)
    
    type_id = db.Column(db.Integer, db.ForeignKey("equipment_type.id", name="fk_equipment_type"), nullable=False)
    type = db.relationship("EquipmentType", back_populates="equipment", lazy="joined")
    
    manufacturer_id = db.Column(db.Integer, db.ForeignKey("manufacturer.id", name="fk_equipment_manufacturer"), nullable=False)
    manufacturer = db.relationship("Manufacturer", back_populates="equipment", lazy="joined")
    
    features = db.relationship(
        "Feature",
        secondary=equipment_feature,
        back_populates="equipment",
        lazy="dynamic"
    )
    instances = db.relationship("Item", back_populates="equipment", lazy="dynamic")
    
    def __getFeatures(self) -> list[str]:
        return [feature.name for feature in self.features.all()]
    
    def getDictionary(self) -> dict:
        return {
            "id": str(self.id),
            "name": self.name,
            "description": self.description,
            "type": self.type.name,
            "manufacturer": self.manufacturer.name,
            "features": self.__getFeatures()
        }
    
    def getDisplayName(self) -> str:
        return self.name


class EquipmentType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False)
    
    __table_args__ = (
        db.UniqueConstraint("name", name="uq_equipment_type_name"),
    )
    
    equipment = db.relationship("Equipment", back_populates="type", lazy="dynamic")


class Feature(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False)
    
    devices = db.relationship(
        "Device",
        secondary=device_feature,
        back_populates="features",
        lazy="dynamic"
    )
    equipment = db.relationship(
        "Equipment",
        secondary=equipment_feature,
        back_populates="features",
        lazy="dynamic"
    )
    
    __table_args__ = (
        db.UniqueConstraint("name", name="uq_feature_name"),
    )


cable_usb_connector = db.Table(
    "cable_usb_connector",
    db.Column("cable_id", db.Integer, db.ForeignKey("cable.id", name="fk_cable_usb_connector_cable")),
    db.Column("usb_connector_id", db.Integer, db.ForeignKey("usb_connector.id", name="fk_cable_usb_connector_usb_connector")),
)


class Cable(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    length_inches = db.Column(db.Integer, nullable=False)
    version = db.Column(db.String(25), nullable=True)
    output_volts = db.Column(db.Integer, nullable=True)
    output_milliamps = db.Column(db.Integer, nullable=True)
    description = db.Column(db.Text, nullable=True)
    
    usb_connectors = db.relationship(
        "UsbConnector",
        secondary=cable_usb_connector,
        back_populates="cables",
        lazy="dynamic"
    )
    
    type_id = db.Column(db.Integer, db.ForeignKey("cable_type.id", name="fk_cable_type"), nullable=False)
    type = db.relationship("CableType", back_populates="cables", lazy="joined")
    
    instances = db.relationship("Item", back_populates="cable", lazy="dynamic")
    
    def __getConnectors(self) -> list[str]:
        return [connector.name for connector in self.usb_connectors.all()]
    
    def getDictionary(self) -> dict:
        connectors = self.__getConnectors()
        return {
            "id": str(self.id),
            "type": self.type.name,
            "length": str(self.length_inches),
            "version": self.version,
            "outputVolts": str(self.output_volts),
            "outputMilliamps": str(self.output_milliamps),
            "usbConnectorA": connectors[0] if connectors else None,
            "usbConnectorB": connectors[1] if connectors else None
        }
    
    def getDisplayName(self) -> str:
        # if self.type == "USB":
        #     connectors = self.__getConnectors()
        #     for connector in connectors:
        #         strings = connector.split("-")
        #         if len(strings) > 1:
        #             ...
        # else:
        return self.type.name


class CableType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False)
    
    __table_args__ = (
        db.UniqueConstraint("name", name="uq_cable_type_name"),
    )
    
    cables = db.relationship("Cable", back_populates="type", lazy="dynamic")


class UsbConnector(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False)
    
    __table_args__ = (
        db.UniqueConstraint("name", name="uq_usb_connector_name"),
    )
    
    cables = db.relationship(
        "Cable",
        secondary=cable_usb_connector,
        back_populates="usb_connectors",
        lazy="dynamic"
    )


class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    inventory_serial = db.Column(db.String(10), nullable=False)
    # is_available = db.Column(db.Boolean, nullable=False, default=True)
    type = db.Column(db.String(9), nullable=False)
    deleted_at = db.Column(db.DateTime, nullable=True)
    
    records = db.relationship("Record", back_populates="item", lazy="dynamic")
    
    current_holder_id = db.Column(db.Integer, db.ForeignKey("user.id", name="fk_item_current_holder"), nullable=True)
    current_holder = db.relationship("User", back_populates="checked_out_items")
    
    book_id = db.Column(db.Integer, db.ForeignKey("book.id", name="fk_item_book"), nullable=True)
    book = db.relationship("Book", back_populates="instances")
    
    device_id = db.Column(db.Integer, db.ForeignKey("device.id", name="fk_item_device"), nullable=True)
    device = db.relationship("Device", back_populates="instances")
    
    equipment_id = db.Column(db.Integer, db.ForeignKey("equipment.id", name="fk_item_equipment"), nullable=True)
    equipment = db.relationship("Equipment", back_populates="instances")
    
    cable_id = db.Column(db.Integer, db.ForeignKey("cable.id", name="fk_item_cable"), nullable=True)
    cable = db.relationship("Cable", back_populates="instances")
    
    __table_args__ = (
        db.UniqueConstraint("inventory_serial", name="uq_item_inventory_serial"),
    )
    
    @property
    def is_available(self) -> bool:
        return self.current_holder == None and self.deleted_at == None
    
    def getDictionary(self) -> dict:
        itemDict = {
            "itemId": self.id,
            "itemType": self.type,
            "inventorySerial": self.inventory_serial,
            "isAvailable": self.is_available,
            "currentHolder": \
                f"{self.current_holder.first_name} {self.current_holder.last_name}" \
                if self.current_holder else None
        }
        definition = self.getItemDefinition()
        definitionDict = {}
        
        if definition:
            definitionDict = definition.getDictionary()
        
        return {**itemDict, **definitionDict}
        
    def getItemDefinition(self):
        match self.type:
            case ItemTypes.BOOK:
                return self.book
            case ItemTypes.DEVICE:
                return self.device
            case ItemTypes.EQUIPMENT:
                return self.equipment
            case ItemTypes.CABLE:
                return self.cable
    
    def getDisplayName(self) -> str:
        definition = self.getItemDefinition()
        
        if not definition:
            raise Exception("Could not get item's definition")
        
        return definition.getDisplayName()
        
    def softDelete(self):
        self.deleted_at = datetime.datetime.now(datetime.timezone.utc)