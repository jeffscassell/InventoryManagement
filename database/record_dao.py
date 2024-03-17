from .abstracts import Database
from .database_item_dummy import DatabaseItemDummy
from .record import Record
from .user import User
from .exceptions import NoResultsReturnedError, NoChangeInDatabaseError
import datetime

class RecordDao:
    database: Database

    def __init__(self, database: Database):
        self.database = database

    def addRecordToDatabase(self,
            dateCheckedOut: datetime.date,
            dateDue: datetime.date,
            inventorySerial: str,
            userId: str
        ) -> int:
        
        record = Record(0, dateCheckedOut, dateDue, None, inventorySerial, userId)
        numberOfChangesMade = self.database.createWithoutId(record)
        if numberOfChangesMade == 0:
            raise NoChangeInDatabaseError
        
        return numberOfChangesMade
    
    def readId(self, recordId: str) -> Record:
        dummy = DatabaseItemDummy("records", "recordId", recordId)
        listOfRows = self.database.read(dummy)
        if len(listOfRows) == 0:
            raise NoResultsReturnedError
        
        return Record(*listOfRows[0])
    
    def readUserCurrentRecords(self, user: User) -> list[Record]:
        dummy = DatabaseItemDummy("records", "userId", user.userId, "AND dateCheckedIn IS NULL")
        listOfRows = self.database.read(dummy)
        listOfRecords = []

        if len(listOfRows) > 0:
            for row in listOfRows:
                listOfRecords.append(Record(*row))
        # listOfRecords.sort()  # if they come out sorted in an acceptable way on their own, i'll remove this
        return listOfRecords
    
    def readOverdue(self) -> list[Record]:
        today = datetime.date.today()
        conditions = f"WHERE dateCheckedIn IS NULL AND datediff(dateDue, {today}) < 0"
        dummy = DatabaseItemDummy("records", "", "", conditions)

        listOfRows = self.database.readAll(dummy)
        listOfRecords = []

        if len(listOfRows) > 0:
            for row in listOfRows:
                listOfRecords.append(Record(*row))
        
        return listOfRecords

    def readOverdueInNumDays(self, numberOfDays: int) -> list[Record]:
        timedeltaOfDays = datetime.timedelta(days=numberOfDays)
        dateOverdue = datetime.date.today() + timedeltaOfDays
        conditions = f"WHERE dateCheckedIn IS NULL AND datediff(dateDue, {dateOverdue}) < 0"
        dummy = DatabaseItemDummy("records", "", "", conditions)

        listOfRows = self.database.readAll(dummy)
        listOfRecords = []
        if len(listOfRows) > 0:
            for row in listOfRows:
                listOfRecords.append(Record(*row))
        
        return listOfRecords
    
    def checkIn(self, record: Record) -> int:
        pass

    def update(self, record: Record) -> int:
        numberOfChangesMade = self.database.update(record)
        if numberOfChangesMade == 0:
            raise NoChangeInDatabaseError
        
        return numberOfChangesMade
    
    def __orderRecords(self, listOfRecords: list[Record]) -> list[Record]:
        pass
    
    # i can't think of a single reason even an admin would need to delete a record

    # def delete(self, record: Record) -> int:
    #     numberOfChangesMade = self.database.delete(record)
    #     if numberOfChangesMade == 0:
    #         raise NoChangeInDatabaseError
        
    #     return numberOfChangesMade
    
    # def buildRecord(self,
    #        dateCheckedOut: datetime.datetime,
    #        inventorySerial: str,
    #        userId: str
    #     ) -> Record:
        
    #     # perform necessary processing here

    #     return Record(0, dateCheckedOut, None, inventorySerial, userId)