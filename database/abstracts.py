from abc import ABC, abstractmethod
from database.mysql_properties_interface import MySqlProperties

class DatabaseItem:
    sqlProperties: MySqlProperties

    def __init__(self, properties: MySqlProperties):
        self.sqlProperties = properties

    @abstractmethod
    def updateProperties():
        pass
