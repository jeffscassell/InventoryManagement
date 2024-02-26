from user import User
from query import Query

class CreateUser(Query):
    # as it appears in use
    # cursor.execute("INSERT INTO user (userId, userFirstName, userLastName, userIsAdmin, userPassword, userEmail, userPhoneNumber) VALUES (?, ?, ?, ?, ?, ?, ?)", [user.userId, user.firstName, user.lastName, user.isAdmin, user.password, user.email, user.phoneNumber])

    sql = ""
    columns = "userId, userFirstName, userLastName, userIsAdmin, userPassword, userEmail, userPhoneNumber"
    def __init__(self, user: User):
        self.listOfValues = [user.userId, user.firstName, user.lastName, user.isAdmin, user.password, user.email, user.phoneNumber]

class ReadUserWithId(Query):
    sql = ""
    def __init__(self, userId: str):
        self.listOfValues = [userId]

class ReadMultiUser(Query):
    sql = ""
    def __init__(self, listOfUsers: list[User]):
        self.listOfValues = []
        for user in listOfUsers:
            self.listOfValues.append(user.userId)

class ReadAllUsers(Query):
    sql = ""
    values = []  # might need some tweaking/removing, depending on how the cursor.execute() function handles this empty list

class UpdateUser(Query):
    sql = ""
    def __init__(self, user: User):
        self.listOfValues = [user.userId, user.firstName, user.lastName, user.isAdmin, user.email, user.phoneNumber]

class DeleteUser(Query):
    sql = ""
    def __init__(self, user: User):
        self.listOfValues = [user.userId]

class DeleteMultiUser(Query):
    sql = ""
    def __init__(self, listOfUsers: list[User]) -> None:
        self.listOfValues = []
        for user in listOfUsers:
            self.listOfValues.append(user.userId)

class Login(Query):
    sql = ""
    def __init__(self, userId: str, userPassword: str) -> None:
        self.listOfValues = [userId, userPassword]