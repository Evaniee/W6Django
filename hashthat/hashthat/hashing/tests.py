from django.test import TestCase
from selenium import webdriver
class FunctionalTestCase(TestCase):
    def setUp(self):
        self.browser=webdriver.Firefox()
    
    # Must start with test_ 
    def test_fred_exists(self):
        # Fetch a page - note use of django default port - so this is the home page
        self.browser.get("http://localhost:8000") # look for the text box on the home page
        self.assertIn('Fred', self.browser.page_source)

    # # Define stuff to do when we finish
    # def tearDown(self):
    #     # close the browser
    #     self.browser.quit()
