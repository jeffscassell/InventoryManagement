from database.database import Database
from database.record import Record

class RecordDao:
    database: Database

    def __init__(self, database: Database):
        self.database = database

    