class User():
    """ A User object for handling lab personnel and their credentials. """
    
    id: str
    firstName: str
    lastName: str
    email: str
    phone: str
    records: str | None
    isAdmin: bool
    isFrozen: bool


    def __init__(self,
                id: str,
                firstName: str,
                lastName: str,
                email: str,
                phone: str,
                isAdmin: bool,
                isFrozen: bool,
                records: str | None = None,
        ):
        self.id = id
        self.firstName = firstName
        self.lastName = lastName
        self.email = email
        self.phone = phone
        self.records = records
        self.isAdmin = isAdmin
        self.isFrozen = isFrozen