from ..database.abstract_database import Database
from ..database.record import Record
from ..database.user import User
from ..database.exceptions import DatabaseEmptyResponseError, NoChangeInDatabaseError
import datetime

class RecordDao:

    def addRecordToDatabase(self, database: Database, record: Record) -> int:
        numberOfChangesMade = database.createWithoutId(record)
        if numberOfChangesMade == 0:
            raise NoChangeInDatabaseError
        
        return numberOfChangesMade
    

    def readId(self, database: Database, recordId: str) -> Record:
        """ Read a specific record ID. """

        # dummy = DatabaseItemDummy("records", "recordId", recordId)
        listOfRecordValueTuples = database.readRecord(recordId)
        if len(listOfRecordValueTuples) == 0:
            raise DatabaseEmptyResponseError
        
        return self.buildRecord(Record(*listOfRecordValueTuples[0]))
    

    def readCurrentRecordsOfUser(self, database: Database, user: User) -> list[Record]:
        """ Read the records in the database that are currently checked out to a user. """

        listOfRecordValueTuples = database.readCurrentRecordsOfUserAbc(user.userAbc)
        listOfRecords = []

        if len(listOfRecordValueTuples) > 0:
            for recordValueTuple in listOfRecordValueTuples:
                listOfRecords.append(Record(*recordValueTuple))
        # listOfRecords.sort()  # if they come out sorted in an acceptable way on their own, i'll remove this
        return listOfRecords


    def readOverdueInNumDays(self, database: Database, numberOfDays: int = 0) -> list[Record]:
        """ Read the records in the database that will be overdue in x number of days. If no integer is provided,
        or the integer is 0, then read the records that are overdue as of today. """

        # timedeltaOfDays = datetime.timedelta(days=numberOfDays)
        # dateOverdue = datetime.date.today() + timedeltaOfDays
        # conditions = f"WHERE dateCheckedIn IS NULL AND datediff(dateDue, {dateOverdue}) < 0"
        # dummy = DatabaseItemDummy("records", "", "", conditions)

        listOfRows = database.readRecordsOverdueInNumDays(numberOfDays)
        listOfRecords = []
        if len(listOfRows) > 0:
            for row in listOfRows:
                listOfRecords.append(Record(*row))
        
        return listOfRecords
    

    def checkIn(self, record: Record) -> int:
        pass


    def update(self, database: Database, record: Record) -> int:
        numberOfChangesMade = database.update(record)
        if numberOfChangesMade == 0:
            raise NoChangeInDatabaseError
        
        return numberOfChangesMade
    

    def buildRecord(self,
            recordId: int,
            inventorySerial: str,
            dateCheckedOut: datetime.date,
            dateDue: datetime.date,
            userAbc: str,
            dateCheckedIn
        ) -> Record:
        
        # perform necessary processing here
        
        return Record(0, dateCheckedOut, dateDue, None, inventorySerial, userAbc)
    

    # if we want to sort records into ascending/descending order based on certain criteria (dates, probably)
    # def __orderRecords(self, listOfRecords: list[Record]) -> list[Record]:
    #     pass
    

    # i can't think of a single reason even an admin would need to delete a record

    # def delete(self, record: Record) -> int:
    #     numberOfChangesMade = self.database.delete(record)
    #     if numberOfChangesMade == 0:
    #         raise NoChangeInDatabaseError
        
    #     return numberOfChangesMade