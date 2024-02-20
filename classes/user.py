from record import Record

class User:
    """ A User object for handling lab personnel and their credentials. """
    
    abc: str  # user ID (abc123)
    firstName: str
    lastName: str
    admin: bool = False  # user does/doesn't have admin privileges

    def __init__(self, abc: str, firstName: str, lastName: str, admin: bool):
        self.abc = abc
        self.firstName = firstName
        self.lastName = lastName
        self.admin = admin

    #