from .abstracts import DatabaseItem
from .database_mysql_interface import MySqlDatabaseInterface

class User(DatabaseItem):
    """ A User object for handling lab personnel and their credentials. """
    
    userId: str  # abc123
    firstName: str
    lastName: str
    isAdmin: bool = False  # user does/doesn't have admin privileges
    userPassword: str
    email: str
    phoneNumber: int

    def __init__(self,
                 userId: str,
                 firstName: str,
                 lastName: str,
                 isAdmin: bool,
                 userPassword: str,
                 email: str,
                 phoneNumber: int
        ):

        self.userId = userId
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
        primaryKey = self.userId
        primaryKeyName = "userId"
        columnsList = (
            "userId",
            "firstName",
            "lastName",
            "isAdmin",
            "userPassword",
            "email",
            "phoneNumber"
        )
        valuesList = (
            self.userId,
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
