import unittest

from python_backend.attributeValidator import AttributeValidator
from python_backend.exceptions import ValidationError



class TestValidateBook(unittest.TestCase):
    
    def setUp(self):
        goodBook1 = {
            "title": "Linux Basics for Hackers",
            "authors": "OccupyTheWeb",
            "isbn": "9781593278557",
            "edition": "1st",
            "year": "2019",
            "pageCount": "211"
        }
        goodBook2 = {
            "title": "Linux Basics for Hackers",
            "authors": "OccupyTheWeb",
            "localBookNumber": "0001",
            "edition": "1st",
            "year": "2019",
            "pageCount": "211"
        }
        self.validator1 = AttributeValidator(goodBook1)
        self.validator2 = AttributeValidator(goodBook2)
    
    def testKnownGood(self):
        formatted = self.validator1.validateAndFormatBook()
        self.assertIsInstance(formatted, dict)
        self.assertEqual(formatted.get("isbn"), "978-159-327-855-7")
        self.assertEqual(formatted.get("year"), 2019)
        self.assertEqual(formatted.get("pageCount"), None)
        self.assertEqual(formatted.get("page_count"), 211)
        
        formatted = self.validator2.validateAndFormatBook()
        
    def testMissingTitle(self):
        self.validator1.attributes["title"] = ""
        self.assertRaises(ValidationError, self.validator1.validateAndFormatBook)
    
    def testMissingAuthors(self):
        self.validator1.attributes["authors"] = []
        self.assertRaises(ValidationError, self.validator1.validateAndFormatBook)
    
    def testMissingIsbn(self):
        self.validator1.attributes["isbn"] = ""
        self.assertRaises(ValidationError, self.validator1.validateAndFormatBook)
    
    def testMissingLocalBookNumber(self):
        self.validator2.attributes["localBookNumber"] = ""
        self.assertRaises(ValidationError, self.validator2.validateAndFormatBook)
    
    def testTitleLong(self):
        self.validator1.attributes["title"] = "This title is beyond 50 characters and will fail validation"
        self.assertRaises(ValidationError, self.validator1.validateAndFormatBook)
    
    def testIsbnShort(self):
        self.validator1.attributes["isbn"] = "978159327855"
        self.assertRaises(ValidationError, self.validator1.validateAndFormatBook)
    
    def testIsbnNotInteger(self):
        self.validator1.attributes["isbn"] = "shfiftyfive"
        self.assertRaises(ValidationError, self.validator1.validateAndFormatBook)
    
    def testEdition(self):
        self.validator1.attributes["edition"] = "edition can only be 25 characters"
        self.assertRaises(ValidationError, self.validator1.validateAndFormatBook)
    
    def testYearLong(self):
        self.validator1.attributes["year"] = "20024"
        self.assertRaises(ValidationError, self.validator1.validateAndFormatBook)
    
    def testYearStr(self):
        self.validator1.attributes["year"] = "fail"
        self.assertRaises(ValidationError, self.validator1.validateAndFormatBook)
    
    def testPageCount(self):
        self.validator1.attributes["pageCount"] = ""
        formatted = self.validator1.validateAndFormatBook()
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
    
    def testPhoneMissing(self):
        self.validator.attributes["phone"] = ""
        formatted = self.validator.validateAndFormatUser()
        self.assertEqual(formatted.get("phone"), "")
    
    def testPasswordWeak(self):
        self.validator.attributes["password"] = "apassword!1"
        self.assertRaises(ValidationError, self.validator.validateAndFormatUser)



if __name__ == "__main__":
    unittest.main()