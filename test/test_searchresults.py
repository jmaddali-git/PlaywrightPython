import pytest
from playwright.sync_api import Page, expect

from pages.home import Homepage
from pages.results import ResultsPage


def test_validateNavigationToTheResultsScreen(page: Page, applicationNavigation):
    homePageobj= Homepage(page)
    resultsObj= ResultsPage(page)

    homePageobj.fillTheDataInSearchBox()
    homePageobj.clickOnGoBtn()    
    resultsObj.validateTheVisibilityOfResultText()


def test_validateTheResultsSideBar(page:Page, applicationNavigation):
    homePageobj= Homepage(page)
    expect(page.get_by_role("searchbox", name="Search Amazon")).to_be_visible()
    page.get_by_role("searchbox", name="Search Amazon").click()
    homePageobj.fillTheDataInSearchBox()
    homePageobj.clickOnGoBtn() 
    expect(page.get_by_text("Popular Shopping Ideas")).to_be_visible()
    expect(page.get_by_text("Eligible for Free Shipping")).to_be_visible()
    expect(page.get_by_text("Brands", exact=True)).to_be_visible()
    expect(page.get_by_text("Condition", exact=True)).to_be_visible()
    expect(page.get_by_text("Price", exact=True)).to_be_visible()    
