class User:
    """ A User object for handling lab personnel and their credentials. """
    
    userId: str  # abc123
    firstName: str
    lastName: str
    isAdmin: int = 0  # user does/doesn't have admin privileges
    userPassword: str
    email: str
    phoneNumber: int

    def __init__(self, *args, **kwargs):
        """
        Can accept 7 arguments in the order:
        userId, firstName, lastName, isAdmin, userPassword, email, phoneNumber

        Or a dictionary with the key/value pairs:
        {"userId":"abc123", "firstName":"John", ...}
        """

        if len(args) == 7:
            userId, firstName, lastName, isAdmin, userPassword, email, phoneNumber = args

            self.userId = userId
            self.firstName = firstName
            self.lastName = lastName
            self.isAdmin = isAdmin
            self.userPassword = userPassword
            self.email = email
            self.phoneNumber = phoneNumber
            return
        elif len(args) == 1 and isinstance(args, tuple):
            if isinstance(args[0], dict):
                dictionary = args[0]
                self.userId = dictionary["userId"]
                self.firstName = dictionary["firstName"]
                self.lastName = dictionary["lastName"]
                self.isAdmin = dictionary["isAdmin"]
                self.userPassword = dictionary["userPassword"]
                self.email = dictionary["email"]
                self.phoneNumber = dictionary["phoneNumber"]
                return
        else:
            raise Exception(f"something went wrong creating User object: args {len(args)} of 7, type {type(args)}\n{print(args)}")
