from flask import request, jsonify
from http import HTTPStatus
from typing import Any

from python_backend import database
from python_backend.exceptions import DatabaseConnectionError, ItemValidationError
from python_backend.apiFunctions import makeMessage, returnDatabaseConnectionError



def addItem(type: str):
    itemData: dict = request.get_json()
    quantityStr: str = itemData.get("quantity", "")
    quantityInt: int  # to make typing happy about quantity being a str, convert to int ahead
    
    if (not quantityStr):
        return makeMessage("Quantity required"), HTTPStatus.BAD_REQUEST
    elif (quantityStr.isdecimal()):  # good path, continue forward
        quantityInt = int(quantityStr)
    else:
        return makeMessage("Quantity must be a positive number"), HTTPStatus.BAD_REQUEST
    
    try:
        serials = database.addNewItems(type, quantityInt, itemData)
        return jsonify(serials), HTTPStatus.CREATED
    except ItemValidationError as e:
        return jsonify(e.errors), HTTPStatus.BAD_REQUEST


def getInstancesOfItem(type: str, id: int):
    items: list[dict[str, Any]] = []
    
    # todo update with ORM
    try:
        items = database.readAllItemsOfTypeById(type, id)
    except DatabaseConnectionError:
        returnDatabaseConnectionError()
    
    return jsonify(items)