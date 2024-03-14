from .abstracts import DatabaseItem
from .database_mysql_interface import MySqlDatabaseInterface

class Dummy(DatabaseItem):
    """
    Used when not all properties of a DatabaseItem object are yet known (User, Book, etc.), but the
    database must be used. The Database requires DatabaseItem objects to function, so a Dummy object is
    used until the full DatabaseItem can be retrieved.
    """

    def __init__(self, table: str, primaryKeyName: str, primaryKey: str|int):
        self.sqlInterface = MySqlDatabaseInterface(table, primaryKeyName, primaryKey, (), ())

    def updateSqlInterface(self) -> None:
        pass
