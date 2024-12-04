import unittest

from python_backend.attributeValidator import AttributeValidator
from python_backend.exceptions import ValidationError



class TestValidateBook(unittest.TestCase):
    
    def setUp(self):
        goodBook = {
            "title": "Linux Basics for Hackers",
            "authors": "OccupyTheWeb",
            "isbn": "9781593278557",
            "edition": "1st",
            "year": "2019",
            "pageCount": "211"
        }
        self.validator = AttributeValidator(goodBook)
    
    def testKnownGood(self):
        formatted = self.validator.validateAndFormatBook()
        self.assertIsInstance(formatted, dict)
        self.assertEqual(formatted.get("isbn"), "978-159-327-855-7")
        self.assertEqual(formatted.get("year"), 2019)
        self.assertEqual(formatted.get("pageCount"), None)
        self.assertEqual(formatted.get("page_count"), 211)
        
    def testMissingTitle(self):
        self.validator.attributes["title"] = ""
        self.assertRaises(ValidationError, self.validator.validateAndFormatBook)
    
    def testMissingAuthors(self):
        self.validator.attributes["authors"] = []
        self.assertRaises(ValidationError, self.validator.validateAndFormatBook)
    
    def testMissingIsbn(self):
        self.validator.attributes["isbn"] = ""
        self.assertRaises(ValidationError, self.validator.validateAndFormatBook)
    
    def testTitleLong(self):
        self.validator.attributes["title"] = "This title is beyond 50 characters and will fail validation"
        self.assertRaises(ValidationError, self.validator.validateAndFormatBook)
    
    def testIsbnShort(self):
        self.validator.attributes["isbn"] = "978159327855"
        self.assertRaises(ValidationError, self.validator.validateAndFormatBook)
    
    def testIsbnNotInteger(self):
        self.validator.attributes["isbn"] = "shfiftyfive"
        self.assertRaises(ValidationError, self.validator.validateAndFormatBook)
    
    def testEdition(self):
        self.validator.attributes["edition"] = "edition can only be 25 characters"
        self.assertRaises(ValidationError, self.validator.validateAndFormatBook)
    
    def testYearLong(self):
        self.validator.attributes["year"] = "20024"
        self.assertRaises(ValidationError, self.validator.validateAndFormatBook)
    
    def testYearStr(self):
        self.validator.attributes["year"] = "fail"
        self.assertRaises(ValidationError, self.validator.validateAndFormatBook)
    
    def testPageCount(self):
        self.validator.attributes["pageCount"] = ""
        formatted = self.validator.validateAndFormatBook()
        self.assertEqual(formatted.get("page_count"), "")
        self.assertEqual(formatted.get("pageCount"), None)


class TestValidateUser(unittest.TestCase):

    def setUp(self):
        goodUser = {
            "email": "averylongfirstname.averylonglastnamee@my.utsa.edu",
            "firstName": "Jeff",
            "lastName": "Cassell",
            "phone": "210-555-1234",
            "password": "Apassword!1"
        }
        self.validator = AttributeValidator(goodUser)
    
    def testKnownGood(self):
        formatted = self.validator.validateAndFormatUser()
        self.assertIsInstance(formatted, dict)
    
    def testMissingEmail(self):
        self.validator.attributes["email"] = ""
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)
    
    def testMissingFirstName(self):
        self.validator.attributes["firstName"] = ""
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)
    
    def testMissingLastName(self):
        self.validator.attributes["lastName"] = ""
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)
    
    def testMissingPassword(self):
        self.validator.attributes["password"] = ""
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)
    
    def testEmailLong(self):
        ...
    
    def testFirstNameLong(self):
        ...
    
    def testLastNameLong(self):
        ...
    
    def testPhoneShort(self):
        ...
    
    def testPhoneLong(self):
        ...
    
    def testPhoneNotInteger(self):
        ...
    
    def testPassword(self):
        ...



if __name__ == "__main__":
    unittest.main()