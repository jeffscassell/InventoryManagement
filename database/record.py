from .abstracts import DatabaseItem
from .database_mysql_interface import MySqlDatabaseInterface
import datetime

class Record(DatabaseItem):
    """ A single record for a single piece of equipment for a single user. """

    recordId: int
    dateCheckedOut: datetime.date
    dateCheckedIn: datetime.date | None
    inventorySerial: str
    userId: str
    sqlInterface = MySqlDatabaseInterface

    # would be useful for distributed systems, where users could be in different timezones,
    # but is unnecessary for our small lab
    # utcOffset: int  # -6 for CST timezone, san antonio's timezone

    # compiling the current time to include the timezone of UTC-6 (CST)
    # currentDateTime = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-6)))

    def __init__(
            self,
            recordId: int,
            dateCheckedOut: datetime.date,
            dateCheckedIn: datetime.date,
            inventorySerial: str,
            userId: str
        ):
        
        self.recordId = recordId
        self.dateCheckedOut = dateCheckedOut
        self.dateCheckedIn = dateCheckedIn
        self.inventorySerial = inventorySerial
        self.userId = userId

        self.updateSqlInterface()
        super().__init__(self.sqlInterface)

    def updateSqlInterface(self):
        table = "records"
        primaryKeyName = "recordId"
        primaryKey = self.recordId
        columnsList = (
            "recordId",
            "dateCheckedOut",
            "dateCheckedIn",
            "inventorySerial",
            "userId"
        )
        valuesList = (
            self.recordId,
            self.dateCheckedOut,
            self.dateCheckedIn,
            self.inventorySerial,
            self.userId
        )
        self.sqlInterface = MySqlDatabaseInterface(table, primaryKeyName, primaryKey, columnsList, valuesList)