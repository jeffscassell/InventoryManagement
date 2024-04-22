from .database_mysql_interface import MySqlDatabaseInterface

from abc import ABC, abstractmethod


class DatabaseItem(ABC):
    # coupled to MySql for type checking, change in the future to whatever the database is using
    # (if anything)
    sqlInterface: MySqlDatabaseInterface

    def __init__(self, sqlInterface: MySqlDatabaseInterface):
        self.sqlInterface = sqlInterface

    # for MySqlDatabase
    @abstractmethod
    def updateSqlInterface():
        """ Manually creates the MySqlProperties object when run, thus "updating" it. """
