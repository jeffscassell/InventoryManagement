from user import User
from inventory import Inventory
# import date library

class Record:
    """ A single record for a single piece of equipment for a single user. """

    recordId: int
    user: User
    inventory: Inventory
    # dateCheckout: 
    # dateCheckin: 

    def __init__(
            self,
            recordId: int,
            user: User,
            inventory: Inventory
    ):
        
        self.recordId = recordId
        self.user = user
        self.inventory = inventory
        # self.dateCheckout = dateCheckout
        # self.dateCheckin = dateCheckin