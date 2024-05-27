class User():
    """ A User object for handling lab personnel and their credentials. """
    
    userAbc: str  # abc123
    firstName: str
    lastName: str
    isAdmin: bool  # user does/doesn't have admin privileges
    userHash: str
    email: str
    phoneNumber: int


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
