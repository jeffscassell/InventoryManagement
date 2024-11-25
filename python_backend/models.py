from python_backend import database
import datetime



db = database.db

class User(db.Model):  # type: ignore -- linting doesn't like this class
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(20), nullable=False)
    last_name = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(50), nullable=False)
    password_hash = db.Column(db.String(64), nullable=False)
    is_admin = db.Column(db.Boolean, nullable=False, default=False)
    is_frozen = db.Column(db.Boolean, nullable=False, default=False)
    last_login = db.Column(db.DateTime, nullable=True)
    phone = db.Column(db.String(14))

    # the "one" side of a one-to-many relationship
    records = db.relationship("Record", back_populates="user", lazy="dynamic")


class Record(db.Model):  # type: ignore
    id = db.Column(db.Integer, primary_key=True)
    date_checked_out = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.datetime.now(datetime.timezone.utc)
    )
    date_due = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.datetime.now(datetime.timezone.utc)+\
            datetime.timedelta(days=7)
    )
    date_checked_in = db.Column(db.DateTime, nullable=True)
    
    # the "many" side of the one-to-many relationship
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    user = db.relationship("User", back_populates="records", lazy="select")
    
    item_id = db.Column(db.Integer, db.ForeignKey("item.id"), nullable=False)
    item = db.relationship("Item", back_populates="records", lazy="select")
    
    def getDaysRemaining(self) -> int:
        return self.date_due - datetime.datetime.now(datetime.timezone.utc)
    
    @property
    def __currentTimeUtc(self) -> datetime.datetime:
        return datetime.datetime.now(datetime.timezone.utc)


class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    inventory_serial = db.Column(db.String(10), nullable=False)
    is_available = db.Column(db.Boolean, nullable=False, default=True)
    type = db.Column(db.String(9), nullable=False)
    
    book_id = db.Column(db.Integer, db.ForeignKey("book.id"), nullable=True)
    device_id = db.Column(db.Integer, db.ForeignKey("device.id"), nullable=True)
    equipment_id = db.Column(db.Integer, db.ForeignKey("equipment.id"), nullable=True)
    cable_id = db.Column(db.Integer, db.ForeignKey("cable.id"), nullable=True)
    
    book = db.relationship("Book", back_populates="instances")
    device = db.relationship("Device", back_populates="instances")
    equipment = db.relationship("Equipment", back_populates="instances")
    cable = db.relationship("Cable", back_populates="instances")


book_author = db.Table(
    "book_author",
    db.Column("book_id", db.Integer, db.ForeignKey("book.id")),
    db.Column("author_id", db.Integer, db.ForeignKey("author.id"))
)


class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50), nullable=False)
    isbn = db.Column(db.String(25), nullable=False)
    edition = db.Column(db.String(25), nullable=True)
    year = db.Column(db.Integer, nullable=True)
    pageCount = db.Column(db.Integer, nullable=True)
    
    authors = db.relationship(
        "Author",
        secondary=book_author,
        back_populates="books",
        lazy="dynamic"
    )
    instances = db.relationship("Item", back_populates="book", lazy="dynamic")


class Author(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    
    books = db.relationship(
        "Book",
        secondary=book_author,
        back_populates="authors",
        lazy="dynamic"
    )


class Manufacturer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False, unique=True)
    
    devices = db.relationship("Device", back_populates="manufacturer", lazy="dynamic")
    equipment = db.relationship("Equipment", back_populates="manufacturer", lazy="dynamic")


device_feature = db.Table(
    "device_feature",
    db.Column("device_id", db.Integer, db.ForeignKey("device.id")),
    db.Column("feature_id", db.Integer, db.ForeignKey("feature.id"))
)


class Device(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    model = db.Column(db.String(25), nullable=True)
    version = db.Column(db.String(25, nullable=True))
    
    type_id = db.Column(db.Integer, db.ForeignKey("device_type.id"), nullable=False)
    type = db.relationship("DeviceType", back_populates="devices", lazy="joined")
    
    manufacturer_id = db.Column(db.Integer, db.ForeignKey("manufacturer.id"), nullable=False)
    manufacturer = db.relationship("Manufacturer", back_populates="devices", lazy="joined")
    
    features = db.relationship(
        "Feature",
        secondary=device_feature,
        back_populates="devices",
        lazy="dynamic"
    )
    addresses = db.relationship("Address", back_populates="device")
    instances = db.relationship("Item", back_populates="device", lazy="dynamic")


class DeviceType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False, unique=True)
    
    devices = db.relationship(
        "Device",
        back_populates="type",
        lazy="dynamic"
    )


class Address(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(25), nullable=False)
    value = db.Column(db.String(50), nullable=False)
    
    device_id = db.Column(db.Integer, db.ForeignKey("device.id"), nullable=False)
    device = db.relationship("Device", back_populates="addresses", lazy="dynamic")


equipment_feature = db.Table(
    "equipment_feature",
    db.Column("equipment_id", db.Integer, db.ForeignKey("equipment.id")),
    db.Column("feature_id", db.Integer, db.ForeignKey("feature.id"))
)


class Equipment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False)
    
    type_id = db.Column(db.Integer, db.ForeignKey("equipment_type.id"), nullable=False)
    type = db.relationship("EquipmentType", back_populates="equipment", lazy="joined")
    
    manufacturer_id = db.Column(db.Integer, db.ForeignKey("manufacturer.id"), nullable=False)
    manufacturer = db.relationship("Manufacturer", back_populates="equipment", lazy="joined")
    
    features = db.relationship(
        "Feature",
        secondary=equipment_feature,
        back_populates="equipment",
        lazy="dynamic"
    )
    instances = db.relationship("Item", back_populates="equipment", lazy="dynamic")


class EquipmentType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False, unique=True)
    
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


cable_usb_connector = db.Table(
    "cable_usb_connector",
    db.Column("cable_id", db.Integer, db.ForeignKey("cable.id")),
    db.Column("usb_connector_id", db.Integer, db.ForeignKey("usb_connector.id"))
)


class Cable(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    length_inches = db.Column(db.Integer, nullable=False)
    version = db.Column(db.String(25), nullable=True)
    output_volts = db.Column(db.Integer, nullable=True)
    output_milliamps = db.Column(db.Integer, nullable=True)
    
    usb_connectors = db.relationship(
        "UsbConnector",
        secondary=cable_usb_connector,
        back_populates="cables",
        lazy="joined"
    )
    
    type_id = db.Column(db.Integer, db.ForeignKey("cable_type.id"), nullable=False)
    type = db.relationship("CableType", back_populates="cables", lazy="joined")
    
    instances = db.relationship("Item", back_populates="cable", lazy="dynamic")


class CableType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False, unique=True)
    
    cables = db.relationship("Cable", back_populates="type", lazy="dynamic")


class UsbConnector(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False, unique=True)
    
    cables = db.relationship(
        "Cable",
        secondary=cable_usb_connector,
        back_populates="usb_connectors",
        lazy="dynamic"
    )