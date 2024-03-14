from .abstracts import Database
from .dummy import Dummy
from .record import Record
import datetime

class RecordDao:
    database: Database

    def __init__(self, database: Database):
        self.database = database

    def addNewRecordToDatabase(self,
            dateCheckedOut: datetime.datetime,
            inventorySerial: str,
            userId: str
        ) -> int:
        record = Record(0, dateCheckedOut, None, inventorySerial, userId)
        return self.database.createWithoutId(record)
    
    def readId(self, recordId: str) -> Record:
        dummy = Dummy("records", "recordId", recordId)
        listOfRows = self.database.read(dummy)
        return Record(*listOfRows[0])
    
    def update(self, record: Record) -> int:
        return self.database.update(record)
    
    def delete(self, record: Record) -> int:
        return self.database.delete(record)
    
    # def buildRecord(self,
    #        dateCheckedOut: datetime.datetime,
    #        inventorySerial: str,
    #        userId: str
    #     ) -> Record:
        
    #     # perform necessary processing here

    #     return Record(0, dateCheckedOut, None, inventorySerial, userId)