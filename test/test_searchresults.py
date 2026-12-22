import pytest
from playwright.sync_api import Page, expect

from pages.home import Homepage
from pages.results import ResultsPage


def test_validateNavigationToTheResultsScreen(page: Page, applicationNavigation,homePageobj):
    #homePageobj= Homepage(page)
    resultsObj= ResultsPage(page)

    homePageobj.fillTheDataInSearchBox("Iphone")
    homePageobj.clickGoBtn()    
    resultsObj.validateTheVisibilityOfResultText()


def test_validateTheResultsSideBar(page:Page, applicationNavigation,homePageobj):
    #homePageobj= Homepage(page)
    resultsObj= ResultsPage(page)
    homePageobj.fillTheDataInSearchBox("Laptop")
    homePageobj.clickGoBtn() 
    resultsObj.validateTheVisibilityOfpopularText()
    resultsObj.validateTheVisibilityOfEligibilityOfFreeShipping()
    resultsObj.validateTheVisibilityOfBrands()
    resultsObj.validateTheVisibilityOfPrice()

     
