from abstracts import Database
from dummy import Dummy
from record import Record

class RecordDao:
    database: Database

    def __init__(self, database: Database):
        self.database = database

    