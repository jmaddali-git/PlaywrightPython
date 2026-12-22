import pytest
from playwright.sync_api import Page , expect
from pages.home import Homepage

@pytest.mark.smoke
def test_homeUI(page: Page,applicationNavigation):
    homePageobj= Homepage(page)
    #homePageobj.validatePageTitle()
    page.wait_for_timeout(5000)
    expect(page.locator('//title[text()="Amazon.com. Spend less. Smile more."]')).to_be_visible=True
    # expect(page).to_have_title('Amazon.com. Spend less. Smile more.')


def test_validateHomeScreenElements(page :Page,applicationNavigation) -> None:
        homePageobj= Homepage(page)
        homePageobj.validateAmazonLogo()
        page.wait_for_timeout(5000)
        homePageobj.validateSearchBoxVisibility()
        homePageobj.validateCartIconVisibility()

               
         