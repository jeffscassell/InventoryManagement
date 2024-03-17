from .abstracts import DatabaseItem
from .database_mysql_interface import MySqlDatabaseInterface

class DatabaseItemDummy(DatabaseItem):
    """
    Used when not all properties of a DatabaseItem object are yet known (User, Book, etc.), but the
    database must be used. The Database requires DatabaseItem objects to function, so a Dummy object is
    used until the full DatabaseItem can be retrieved.
    """

    def __init__(self,
            table: str,
            primaryKeyName: str,
            primaryKey: str|int,
            conditions: str = None
        ):
        """ The conditions variable is used create a more specialized query. """
        
        self.sqlInterface = MySqlDatabaseInterface(table, primaryKeyName, primaryKey, (), (), conditions)

    def updateSqlInterface(self) -> None:
        pass
