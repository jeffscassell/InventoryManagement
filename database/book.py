from database.inventory import Inventory

class Book(Inventory):
    """ A concrete Inventory subclass for books. """

    bookId: int
    title: str
    author: str
    publishYear: int
    pageCount: int
    isbn: int  # should be 13 digits
    
    def __init__(
            self,
            inventorySerial: int,
            locationId: int,
            bookId: int,
            title: str,
            author: str,
            publishYear: int,
            pageCount: int,
            isbn: int = None,
            projectId: int = None,
            listOfPictureIds: list[int] = None  # can we store lists in SQL database?
        ):
        
        super().__init__(inventorySerial, locationId, projectId, listOfPictureIds)

        self.bookId = bookId
        self.author = author
        self.title = title
        self.publishYear = publishYear
        self.pageCount = pageCount
        self.isbn = isbn

    def getAttributeList(self) -> list:
        return (
            self.inventorySerial,
            self.locationId,
            self.bookId,
            self.author,
            self.title,
            self.publishYear,
            self.pageCount,
            self.isbn,
            self.projectId,
            self.listOfPictureIds
        )