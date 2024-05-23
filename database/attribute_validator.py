from inventory_item_attributes import InventoryItemAttributes


class AttributeValidator():
    """ A helper class with static methods for validating the attributes of individual
    types of inventory items, e.g., A Book's ISBN is the appropriate amount of digits. """


    @staticmethod
    def validateBook(attributes: InventoryItemAttributes) -> dict[str, list]:
        errorsDict = {}

        # title
        title = attributes.getProperty("title")
        titleErrorList = []
        if title == "":
            titleErrorList.append("Empty title")
        if len(title) > 45:
            titleErrorList.append("Title length exceeds 45 characters")
        if len(titleErrorList) > 0:
            errorsDict["title"] = titleErrorList

        # author
        author = attributes.getProperty("author")
        authorErrorList = []
        if author == "":
            authorErrorList.append("Empty author")
        if len(author) > 45:
            authorErrorList.append("Author length exceeds 45 characters")
        if len(authorErrorList) > 0:
            errorsDict["author"] = authorErrorList

        # book edition
        edition = attributes.getProperty("edition")
        editionErrorList = []
        if len(edition) > 45:
            editionErrorList.append("Book edition exceeds 45 characters")
        if len(editionErrorList) > 0:
            errorsDict["edition"] = editionErrorList

        # publish year
        publishYear: str = attributes.getProperty("publishYear")
        publishYearErrorList = []
        if not publishYear.isdecimal():
            publishYearErrorList.append("Publish year must only be numbers")
        if len(publishYear) != 4:
            publishYearErrorList.append("Publish year must be 4 characters")
        if len(publishYearErrorList) > 0:
            errorsDict["publishYear"] = publishYearErrorList

        # page count
        pageCount: str = attributes.getProperty("pageCount")
        pageCountErrorList = []
        if not pageCount.isdecimal():
            pageCountErrorList.append("Page count must only be numbers")
        if len(pageCount) > 4:
            pageCountErrorList.append("Page count exceeds 4 characters")
        if len(pageCountErrorList) > 0:
            errorsDict["pageCount"] = pageCountErrorList

        # ISBN
        isbn: str = attributes.getProperty("isbn")
        isbnErrorList = []
        if isbn == "":
            isbnErrorList.append("Empty ISBN")
        if len(isbn) != 10 and len(isbn) != 13:
            isbnErrorList.append("ISBN must be either 10 characters (pre-2007) or 13 characters")
        if not isbn.isdecimal():
            isbnErrorList.append("ISBN must only be numbers")
        if len(isbnErrorList) > 0:
            errorsDict["isbn"] = isbnErrorList

        return errorsDict
        
    
    def validateDevice(self, attributes: InventoryItemAttributes) -> dict:
        pass
    

    def validateIO_Cable(self, attributes: InventoryItemAttributes) -> dict:
        pass
    

    def validateEquipment(self, attributes: InventoryItemAttributes) -> dict:
        pass