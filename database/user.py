class User:
    """ A User object for handling lab personnel and their credentials. """
    
    userId: str  # abc123
    firstName: str
    lastName: str
    isAdmin: bool = False  # user does/doesn't have admin privileges
    userPassword: str
    email: str
    phoneNumber: str

    def __init__(
            self,
            userId: str,
            firstName: str,
            lastName: str,
            isAdmin: bool,
            userPassword: str,
            email: str,
            phoneNumber: str
        ):

        self.userId = userId
        self.firstName = firstName
        self.lastName = lastName
        self.isAdmin = isAdmin
        self.userPassword = userPassword
        self.email = email
        self.phoneNumber = phoneNumber

    #