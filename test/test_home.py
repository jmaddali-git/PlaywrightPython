import pytest
from playwright.sync_api import Page , expect

@pytest.mark.smoke
def test_homeUI(page: Page,applicationNavigation):
    page.wait_for_timeout(5000)
    expect(page.locator('//title[text()="Amazon.com. Spend less. Smile more."]')).to_be_visible=True
    # expect(page).to_have_title('Amazon.com. Spend less. Smile more.')


def test_validateHomeScreenElements(page :Page,applicationNavigation) -> None:
      expect(page.get_by_role("link", name="Amazon", exact=True)).to_be_visible(timeout=20000)
      expect(page.get_by_role("searchbox", name="Search Amazon")).to_be_visible()
      expect(page.get_by_role("link", name="items in cart")).to_be_visible()    