from database.abstracts import DatabaseItem
from database.mysql_properties_interface import MySqlProperties

class Dummy(DatabaseItem):
    """
    Used when not all properties of a DatabaseItem object are yet known (User, Book, etc.), but the
    database must be used. The Database requires DatabaseItem objects to function, so a Dummy object is
    used until the full DatabaseItem can be retrieved.
    """
    sqlProperties: MySqlProperties

    def __init__(self, table: str, primaryKey: str|int, primaryKeyName: str):
        self.sqlProperties = MySqlProperties(table, primaryKey, primaryKeyName, (), ())