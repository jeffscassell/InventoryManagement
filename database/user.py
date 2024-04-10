from .abstracts import DatabaseItem
from .database_mysql_interface import MySqlDatabaseInterface

class User(DatabaseItem):
    """ A User object for handling lab personnel and their credentials. """
    
    userAbc: str  # abc123
    firstName: str
    lastName: str
    isAdmin: bool = False  # user does/doesn't have admin privileges
    userPassword: str
    email: str
    phoneNumber: int

    def __init__(self,
                 userAbc: str,
                 firstName: str,
                 lastName: str,
                 isAdmin: bool,
                 userPassword: str,
                 email: str,
                 phoneNumber: int
        ):

        self.userAbc = userAbc
        self.firstName = firstName
        self.lastName = lastName
        self.isAdmin = isAdmin
        self.email = email
        self.phoneNumber = phoneNumber
        self.userPassword = userPassword

        # interface for use with Database
        self.updateSqlInterface()
        super().__init__(self.sqlInterface)
    
    def updateSqlInterface(self) -> None:
        table = "users"
        primaryKey = self.userAbc
        primaryKeyName = "user_abc123"
        columnsList = (
            "user_abc123",
            "user_firstName",
            "user_lastName",
            "user_isAdmin",
            "user_hash",
            "user_email",
            "user_phoneNumber"
        )
        valuesList = (
            self.userAbc,
            self.firstName,
            self.lastName,
            self.isAdmin,
            self.userPassword,
            self.email,
            self.phoneNumber
        )

        self.sqlInterface = MySqlDatabaseInterface(
            table,
            primaryKeyName,
            primaryKey,
            columnsList,
            valuesList
        )
