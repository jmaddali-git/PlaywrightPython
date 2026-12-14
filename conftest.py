import pytest
# a fixture can be called into another fixture or you can call a fixture into a test case
# a fixture cannot be called into a normal method.
#yield is for postcondition. for precondition we can skip yield

@pytest.fixture()
def applicationNavigation(page):
    page.goto("https://www.amazon.com/")
    