# import hashlib
from database.mysql_properties_interface import MySqlProperties
from database.abstracts import DatabaseItem

class User(DatabaseItem):
    """ A User object for handling lab personnel and their credentials. """
    
    userId: str  # abc123
    firstName: str
    lastName: str
    isAdmin: int = 0  # user does/doesn't have admin privileges
    userPassword: str
    email: str
    phoneNumber: int
    sqlProperties: MySqlProperties  # interfaces with the MySqlDatabase class

    def __init__(self,
                 userId: str,
                 firstName: str,
                 lastName: str,
                 isAdmin: int,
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
        # userPassword = self.__hashPassword(userPassword)
        self.userPassword = userPassword

        # MySql Properties
        self.updateProperties()

        super().__init__(self.sqlProperties)
        return
    
    def updateProperties(self) -> None:
        # needs to be saved to the class, in addition to the properties class, for updating purposes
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

        self.sqlProperties = MySqlProperties(
            table,
            primaryKey,
            primaryKeyName,
            columnsList,
            valuesList
        )

    # def __hashPassword(self, password: str) -> str:
    #     # salt the password
    #     password += "SaltYourN00dles!"

    #     # convert password to byte string
    #     bytesPassword = password.encode()

    #     # hash the password
    #     return hashlib.sha256(bytesPassword).hexdigest()

    