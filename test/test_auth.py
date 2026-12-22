import os

import pytest
from playwright.sync_api import Page

from pages.auth import AuthPage
from utils.dataHandling import jsonHandling


def test_amazon_sign_in(page: Page, applicationNavigation) -> None:
    creds = jsonHandling('data\\creds.json')
    email = creds["positiveCreds"]["username"]
    password = creds["positiveCreds"]["password"]

    auth_page = AuthPage(page)
    auth_page.openSignIn()
    auth_page.signIn(email, password)
    auth_page.validateSignedIn()
