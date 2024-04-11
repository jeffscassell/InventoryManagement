from .abstracts import DatabaseItem
from .database_mysql_interface import MySqlDatabaseInterface
from pandas import DataFrame
class User(DatabaseItem):
    """ A User object for handling lab personnel and their credentials. """
    
    userAbc: str  # abc123
    firstName: str
    lastName: str
    isAdmin: bool  # user does/doesn't have admin privileges
    userHash: str
    email: str
    phoneNumber: int

    def __init__(self,
                dataFrame: DataFrame
        ):

        self.userAbc = dataFrame.at[0,'user_abc']
        self.firstName = dataFrame.at[0,'user_firstName']
        self.lastName = dataFrame.at[0,'user_lastName']
        self.isAdmin = dataFrame.at[0,'user_isAdmin']
        self.email = dataFrame.at[0,'user_email']
        self.phoneNumber = dataFrame.at[0,'user_phoneNumber']
        self.userHash = dataFrame.at[0,'user_hash']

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
