from abc import ABC

class Query(ABC):
    """ The abstract superclass for all SQL queries to be used with the MySQLDatabase class. """

    sql: str
    listOfValues: list