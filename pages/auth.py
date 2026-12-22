import re

import allure
from playwright.sync_api import Page, expect


class AuthPage:
    def __init__(self, page: Page) -> None:
        self.signInLink = page.get_by_role("link", name="Sign in", exact=True)
        self.emailTextbox = page.get_by_role("textbox",name="Enter mobile number or email")
        self.continueButton = page.get_by_role("button",name="Continue",exact=True)
        self.passwordTextbox = page.get_by_role("textbox",name="Password",exact=True)
        self.submitButton = page.get_by_role("button",name="Sign in",exact=True)
        self.cartLink = page.get_by_role("link", name="items in cart")

    def openSignIn(self) -> None:
        self.signInLink.click()

    def signIn(self, email: str, password: str) -> None:
        self.emailTextbox.fill(email)
        self.continueButton.click()
        self.passwordTextbox.fill(password)
        self.submitButton.click()

    def validateSignedIn(self) -> None:
        expect(self.cartLink).to_be_visible(timeout=20_000)