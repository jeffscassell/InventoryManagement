from flask import make_response

from python_backend import app, database
from python_backend.user import User
from python_backend.record import Record
from python_backend.labTypes import ItemTypes, AddressTypes
from python_backend.apiFunctions import *
from python_backend.exceptions import DatabaseConnectionError, NotFoundError
from python_backend.controllers import authenticationController, itemController, userController
# todo remove unused imports after development


#======================
# Authentication routes
#======================

@app.route("/authenticate", methods=["POST"])
def login():
    return authenticationController.handleLogin(database)


@app.route("/refresh", methods=["GET"])
def refreshAccessToken():
    return authenticationController.handleAccessTokenRefresh()


@app.route("/logout", methods=["POST"])
def logout():
    return authenticationController.handleLogout()

#============
# User routes
#============

@app.route("/register", methods=["POST"])
def register():
    return userController.register()


@app.route("/users", defaults={"id": None}, methods=["GET"])
@app.route("/users/<int:id>", methods=["GET", "PATCH", "DELETE"])
@tokenRequired
def handleUsers(user: User, id: int):
    # admin required for everything
    if (not user.isAdmin):
        return makeMessage("Admin privilege required"), HTTPStatus.FORBIDDEN

    
    if (id == None and request.method == "GET"):
        return userController.getAllUsers()

    
    if (id != None and request.method == "GET"):
        return userController.getSingleUser(id)
    
    
    if (id != None and request.method == "PATCH"):
        return userController.updateUser(id)
    
    
    if (id != None and request.method == "DELETE"):
        # todo soft delete a user
        ...
    
    
    return {}, HTTPStatus.NOT_FOUND

#=================
# Inventory routes
#=================

@app.route("/allItems/<string:type>", defaults={"id": None}, methods=["POST"])  # add a new item group (e.g., 4 new instances of "C Programming" book)
@app.route("/allItems/<string:type>/<int:id>", methods=["GET", "PATCH", "DELETE"])  # fetch, update, or delete an item group
@tokenRequired
def handleInventoryItem(user: User, type: str, id: int):
    """
    Handle all instances ("item group") of a single inventory item (need type, optional id for a specific item).
    E.g., retrieve information on all copies of the "Linux Basics for Hackers" book.
    """
    
    if (not type in ItemTypes):
        return makeMessage("Invalid item type"), HTTPStatus.BAD_REQUEST
    
    
    # add new items
    if (id == None and request.method == "POST"):
        if (not user.isAdmin):
            return makeMessage("Admin privilege required"), HTTPStatus.FORBIDDEN
        
        return itemController.addItem(type)
    
    
    # get all instances of item id
    if (id != None and request.method == "GET"):
        return itemController.getInstancesOfItem(type, id)
    
    
    # update properties of item id
    if (id != None and request.method == "PATCH"):
        if (not user.isAdmin):
            return {}, HTTPStatus.FORBIDDEN
        
        # todo implement updates to item of a matching id
    
    # soft delete all instances of item id
    if (id != None and request.method == "DELETE"):
        if (not user.isAdmin):
            return {}, HTTPStatus.FORBIDDEN
        
        # todo implement soft delete of all items of a matching id
    
    
    return makeMessage("Not found"), HTTPStatus.NOT_FOUND


@app.route("/singleItem/<string:inventorySerial>", methods=["GET", "PATCH", "DELETE"])
@tokenRequired
def viewItem(user: User, inventorySerial: str):
    """
    Access a singular, specific item from inventory. Returns the item details as well as its type.
    e.g., fetch the single "Linux Basics for Hackers" book with the specified inventory serial.
    """
    
    # no admin required
    if (inventorySerial and request.method == "GET"):
        try:
            item = database.readItem(inventorySerial)
        except NotFoundError:
            return {}, HTTPStatus.NOT_FOUND
        
        return item
    
    # todo implement updating an item
    # admin required
    
    # todo implement soft deleting an item
    # admin required
    
    return {}, HTTPStatus.NOT_FOUND


@app.route("/inventory", methods=["GET"])
@tokenRequired
def inventory(user: User):
    """
    Return all inventory item groups of all item types. e.g., 4 "Linux Basics for Hackers" books and
    2 "C Programming" books, 3 "Ring Doorbell" devices, etc.).
    An expensive call to make to the database.
    """
    
    # TODO implement caching (use a global to track when any of the items change to clear cache, or modify cache directly with change)
    
    # fetch all book groups
    bookGroups = None
    try:
        bookGroups = database.readAllItemGroupsByType(ItemTypes.BOOK)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
        
    # fetch all device groups
    deviceGroups = None
    try:
        deviceGroups = database.readAllItemGroupsByType(ItemTypes.DEVICE)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    # fetch all equipment groups
    equipmentGroups = None
    try:
        equipmentGroups = database.readAllItemGroupsByType(ItemTypes.EQUIPMENT)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
        
    # fetch all cable groups
    cableGroups = None
    try:
        cableGroups = database.readAllItemGroupsByType(ItemTypes.CABLE)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    
    itemGroups = {"itemGroups": {
        "books": bookGroups,
        "devices": deviceGroups,
        "equipment": equipmentGroups,
        "cables": cableGroups
    }}
    
    return jsonify(itemGroups)

#==================================
# Records/check-in/check-out routes
#==================================

@app.route("/checkIn/<string:serial>", methods=["POST"])
@tokenRequired
def checkInItem(user: User, serial: str):
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    if (serial):
        try:
            database.checkIn(serial)
        except NotFoundError:
            return {}, HTTPStatus.NOT_FOUND
        
        return {}, HTTPStatus.OK


@app.route("/checkOut/<string:serial>", methods=["POST"])
@tokenRequired
def checkOutItem(user: User, serial: str):
    if user.isFrozen:
        return {}, HTTPStatus.FORBIDDEN
    
    if (serial):
        try:
            database.checkOut(serial, int(user.id))
        except NotFoundError:
            return {}, HTTPStatus.NOT_FOUND
        
        return {}, HTTPStatus.OK
    
    return {}, HTTPStatus.NOT_FOUND


@app.route("/records/all", defaults={"id": None}, methods=["GET"])
@app.route("/records/user/<int:id>", methods=["GET"])
@tokenRequired
def getUserRecords(user: User, id: int):
    """
    Fetch a user's open *and closed* records.
    """
    
    # get all records, open and closed, from current user
    if (id == None):
        try:
            records = database.readAllRecordsOfUser(int(user.id))
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
        
        return jsonify(records)
    
    
    # get all records, open and closed, from a specific user
    if (id != None):
        if (not user.isAdmin):
            return {}, HTTPStatus.FORBIDDEN
        
        try:
            records = database.readAllRecordsOfUser(id)
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
        
        return jsonify(records)
    
    return {}, HTTPStatus.NOT_FOUND


@app.route("/records/overdue", defaults={"days": -1}, methods=["GET"])
@app.route("/records/overdue/<int:days>", methods=["GET"])
@tokenRequired
def getOverdueRecords(user: User, days: int):
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    try:
        records = database.readRecordsOverdueInNumDays(days)
    except Exception as e:
        print(e)
        return {}, HTTPStatus.INTERNAL_SERVER_ERROR
    
    return jsonify(records)


@app.route("/records", defaults={"id": None}, methods=["GET"])
@app.route("/records/<int:id>", methods=["GET", "PATCH", "DELETE"])
@tokenRequired
def handleRecords(user: User, id: int):
    """
    Fetch current user's open records, or any user's specific single record.
    """
    
    # get open records for current user
    if (id == None and request.method == "GET"):
        records = []
        
        try:
            records = database.readOpenRecordsOfUser(user.id)
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
            
        return jsonify(records)
    
    
    # get specific record matching id
    if (id != None and request.method == "GET"):
        record = {}
        
        try:
            record = database.readRecord(id)
        except DatabaseConnectionError:
            returnDatabaseConnectionError()
        
        # if current user is not the owner of the record, and is not an admin
        if (record.get("userId") != user.id):
            if (not user.isAdmin):
                return {}, HTTPStatus.FORBIDDEN

        return jsonify(record)
        
    return {}, HTTPStatus.NOT_FOUND

#===============================
# Routes for misc. list fetching
#===============================

@app.route("/manufacturers", methods=["GET"])
@tokenRequired
def getManufacturers(user: User):
    """ Fetch list of manufacturers. """
    
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    try:
        manufacturers = database.readManufacturers()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(manufacturers)


@app.route("/features", methods=["GET"])
@tokenRequired
def getFeatures(user: User):
    """ Fetch list of features. """
    
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    try:
        features = database.readFeatures()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(features)


@app.route("/addressTypes", methods=["GET"])
@tokenRequired
def getAddressTypes(user: User):
    """ Fetch list of address types (IPv4, MAC, etc.). """
    
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    try:
        addressTypes = database.readAddressTypes()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(addressTypes)


@app.route("/equipmentTypes", methods=["GET"])
@tokenRequired
def getEquipmentTypes(user: User):
    """ Fetch list of equipment types. """
    
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    try:
        equipmentTypes = database.readEquipmentTypes()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(equipmentTypes)


@app.route("/deviceTypes", methods=["GET"])
@tokenRequired
def getDeviceTypes(user: User):
    """ Fetch list of device types. """
    
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    try:
        deviceTypes = database.readDeviceTypes()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(deviceTypes)


@app.route("/cableTypes", methods=["GET"])
@tokenRequired
def getCableTypes(user: User):
    """ Fetch list of cable types. """
    
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    try:
        cableTypes = database.readCableTypes()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(cableTypes)


@app.route("/usbConnectors", methods=["GET"])
@tokenRequired
def getUsbConnectors(user: User):
    """ Fetch list of device types. """
    
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    try:
        usbConnectors = database.readUsbConnectors()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(usbConnectors)


@app.route("/authors", methods=["GET"])
@tokenRequired
def getAuthors(user: User):
    """ Fetch authors list. """
    
    if (not user.isAdmin):
        return {}, HTTPStatus.FORBIDDEN
    
    try:
        authors = database.readAuthors()
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
        
    return jsonify(authors)