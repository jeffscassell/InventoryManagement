from flask import request, jsonify
from http import HTTPStatus
from typing import Any

from python_backend import database
from python_backend.labTypes import ItemTypes
from python_backend.exceptions import DatabaseConnectionError
from python_backend.apiFunctions import makeMessage, returnDatabaseConnectionError
from python_backend.attributeValidator import AttributeValidator



def addItem():
    itemData: dict = request.get_json()
    quantityStr: str = itemData.get("quantity", "")
    quantityInt: int  # to make typing happy about quantity being a str, convert to int ahead
    
    if (not quantityStr):
        return makeMessage("Quantity required"), HTTPStatus.BAD_REQUEST
    elif (quantityStr.isdecimal()):  # good path, continue forward
        quantityInt = int(quantityStr)
    else:
        return makeMessage("Quantity must be a positive number"), HTTPStatus.BAD_REQUEST
    
    errors = {}
    
    # todo probably remove after ORM implementation
    match type:
        case ItemTypes.BOOK:
            errors = AttributeValidator.validateBook(itemData)
        case ItemTypes.DEVICE:
            errors = AttributeValidator.validateDevice(itemData)
        case ItemTypes.EQUIPMENT:
            errors = AttributeValidator.validateEquipment(itemData)
        case ItemTypes.CABLE:
            errors = AttributeValidator.validateIO_Cable(itemData)

    if (len(errors) > 0):
        return jsonify({"errors": errors}), HTTPStatus.BAD_REQUEST
    
    # todo add items via ORM instead of raw SQL.. it's just gonna save a lot of time
    # todo return the serial numbers for every item added
    for _ in range(quantityInt):
        break
    
    # todo remove after development
    serials = []
    for x in range(quantityInt):
        serials.append(f"ICF-0000{x}")
    
    return jsonify(serials), HTTPStatus.CREATED


def getAllOfItem(type: str, id: int):
    items: list[dict[str, Any]] = []
        
    # todo update with ORM
    try:
        items = database.readAllItemsOfTypeById(type, id)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
        
    return jsonify(items)