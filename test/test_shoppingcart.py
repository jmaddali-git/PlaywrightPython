from playwright.sync_api import Page
import pytest

from pages.home import Homepage
from pages.productDetails import ProductDetailsPage
from pages.results import ResultsPage
from pages.shoppingCart import ShoppingCartPage


@pytest.mark.spc
def test_add_iphone_to_cart_and_validate_item(page: Page, applicationNavigation) :
    homePage = Homepage(page)
    homePage.fillTheDataInSearchBox("iPhone")
    homePage.clickOnGoBtn()

    resultsPage = ResultsPage(page)
    page.pause()
    resultsPage.selectFirstIphoneResult()

    productPage = ProductDetailsPage(page)
    product_title = productPage.getProductTitle()
    
    productPage.addProductToCart()

    homePage.clickOnCartIcon()

    cartPage = ShoppingCartPage(page)
    cartPage.validateShoppingCartScreen()
    cartPage.validateProductIsInCart(product_title)