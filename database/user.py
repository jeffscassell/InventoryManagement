from ..deprecated.abstract_database_item import DatabaseItem
from ..deprecated.database_interface_mysql import MySqlDatabaseInterface
from ..deprecated.user_dao import UserDao

class User(DatabaseItem):
    """ A User object for handling lab personnel and their credentials. """
    
    userAbc: str  # abc123
    firstName: str
    lastName: str
    isAdmin: bool  # user does/doesn't have admin privileges
    userHash: str
    email: str
    phoneNumber: int
    dao: UserDao


    def __init__(self,
                userAbc: str,
                firstName: str,
                lastName: str,
                userHash,
                isAdmin: bool,
                email: str,
                phoneNumber: int
        ):

        self.userAbc = userAbc
        self.firstName = firstName
        self.lastName = lastName
        self.isAdmin = isAdmin
        self.email = email
        self.phoneNumber = phoneNumber
        self.userHash = userHash
        self.dao = UserDao

        self.updateSqlInterface()
        super().__init__(self.sqlInterface)
    

    def updateSqlInterface(self) -> None:
        table = "user"
        mainKey = self.userAbc
        mainKeyName = "user_abc"
        columnsList = (
            "user_abc",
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
            self.userHash,
            self.email,
            self.phoneNumber
        )

        self.sqlInterface = MySqlDatabaseInterface(
            table,
            mainKeyName,
            mainKey,
            columnsList,
            valuesList
        )
