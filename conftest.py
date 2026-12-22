import allure
import pytest
# a fixture can be called into another fixture or you can call a fixture into a test case
# a fixture cannot be called into a normal method.
#yield is for postcondition. for precondition we can skip yield

from pages.home import Homepage
from pages.results import ResultsPage

@pytest.fixture()
def applicationNavigation(page):
    page.goto("https://www.amazon.com/")

#creating a fixture for object creation

@pytest.fixture()
def homePageobj(page):
    obj1= Homepage(page)
    return obj1
        
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    status = outcome.get_result()
    if status.failed:
        page = item.funcargs.get("page")

        if page:
            screenshot = page.screenshot()
            allure.attach(
                screenshot,
                name = "Error screen",
                attachment_type = allure.attachment_type.PNG
            )