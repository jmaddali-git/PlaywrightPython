import re

import allure
from playwright.sync_api import Page, expect


class ShoppingCartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cartHeading = page.get_by_role(
            "heading",
            name=re.compile(r"All Carts|Shopping Cart|Your Amazon Cart", re.IGNORECASE),
        ).first
        self.activeCart = page.locator("#sc-active-cart")

    @allure.step("validateShoppingCartScreen")
    def validateShoppingCartScreen(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/gp/cart/view\.html"))
        expect(self.cartHeading).to_be_visible(timeout=20000)

    @allure.step("validateProductIsInCart")
    def validateProductIsInCart(self, product_title: str) -> None:
        expect(self.activeCart).to_contain_text(product_title, timeout=20000)