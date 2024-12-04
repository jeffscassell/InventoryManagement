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
        self.assertEqual(self.validator.attributes.get("phone"), "(210) 555-1234")
        self.assertEqual(self.validator.attributes.get("firstName"), None)
        self.assertEqual(self.validator.attributes.get("first_name"), "Jeff")
        self.assertEqual(self.validator.attributes.get("lastName"), None)
        self.assertEqual(self.validator.attributes.get("last_name"), "Cassell")
    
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
        # over 50 characters
        self.validator.attributes["email"] = "averylongfirstname.anevenlongerlastname@my.utsa.edu"
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)
    
    def testFirstNameLong(self):
        # over 18 characters
        self.validator.attributes["firstName"] = "a name 19+ characters"
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)
    
    def testLastNameLong(self):
        # over 18 characters
        self.validator.attributes["lastName"] = "a name 19+ characters"
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)
    
    def testPhoneShort(self):
        self.validator.attributes["phone"] = "210555123"
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)
    
    def testPhoneLong(self):
        self.validator.attributes["phone"] = "21055512344"
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)
    
    def testPhoneDashes(self):
        self.validator.attributes["phone"] = "210-555-1234"
        self.validator.validateAndFormatUser()
        self.assertEqual(self.validator.attributes.get("phone"), "(210) 555-1234")
    
    def testPhonePeriods(self):
        self.validator.attributes["phone"] = "210.555.1234"
        formatted = self.validator.validateAndFormatUser()
        self.assertEqual(formatted.get("phone"), "(210) 555-1234")
    
    def testPhoneSpaces(self):
        self.validator.attributes["phone"] = "210 555 1234"
        formatted = self.validator.validateAndFormatUser()
        self.assertEqual(formatted.get("phone"), "(210) 555-1234")
    
    def testPhoneAlreadyFormatted(self):
        self.validator.attributes["phone"] = "(210) 555-1234"
        formatted = self.validator.validateAndFormatUser()
        self.assertEqual(formatted.get("phone"), "(210) 555-1234")
    
    def testPasswordWeak(self):
        self.validator.attributes["password"] = "apassword!1"
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)



if __name__ == "__main__":
    unittest.main()