from database.user import User
from database.inventory import Inventory
import datetime

class Record:
    """ A single record for a single piece of equipment for a single user. """

    recordId: int
    user: User
    inventory: Inventory
    dateCheckedOut: datetime.date
    dateCheckedIn: datetime.date

    def __init__(
            self,
            recordId: int,
            user: User,
            inventory: Inventory,
            dateCheckedOut: datetime.date,
            dateCheckedIn: datetime.date
        ):
        
        self.recordId = recordId
        self.user = user
        self.inventory = inventory
        self.dateCheckedOut = dateCheckedOut
        self.dateCheckedIn = dateCheckedIn

    def getAttributeList(self) -> list:
        return (
            self.recordId,
            self.user,
            self.inventory,
            self.dateCheckedOut,
            self.dateCheckedIn
        )