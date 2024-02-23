from record import Record

class User:
    """ A User object for handling lab personnel and their credentials. """
    
    userId: str  # abc123
    firstName: str
    lastName: str
    admin: bool = False  # user does/doesn't have admin privileges
    password: str

    def __init__(
            self,
            userId: str,
            firstName: str,
            lastName: str,
            admin: bool,
            password: str
        ):

        self.userId = userId
        self.firstName = firstName
        self.lastName = lastName
        self.admin = admin
        self.password = password

    #