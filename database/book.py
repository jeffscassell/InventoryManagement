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
            inventoryId: int,
            locationId: int,
            bookId: int,
            title: str,
            author: str,
            publishYear: int,
            pageCount: int,
            isbn: int = None,
            projectId: int = None,
            pictureId: list[int] = None
        ):
        
        super().__init__(inventoryId, locationId, projectId, pictureId)

        self.bookId = bookId
        self.author = author
        self.title = title
        self.publishYear = publishYear
        self.pageCount = pageCount
        self.isbn = isbn
        self.inventoryId = inventoryId