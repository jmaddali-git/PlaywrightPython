from playwright.sync_api import Page , expect

class Homepage:
    def __init__(self, page):
        self.searchBox = page.get_by_role("searchbox", name="Search Amazon")
        self.goBtn = page.get_by_role("button", name="Go", exact=True)
        #self.amazonLogo = page.get_by_role("link", name="Amazon", )
        self.amazonLogo = page.locator("//div[@id='nav-logo']")
        self.cartIcon = page.get_by_role("link", name="items in cart")
        self.SignIn =  page.get_by_role("link", name="Hello, sign in Account & Lists")

    # method to represent the action ( creating a constructor)

    def fillTheDataInSearchBox(self, product):
        self.searchBox.fill(product)       

        # method to click on search go button

    def clickGoBtn(self):
        self.goBtn.click()  

        # method to click on sign in link

    def clickSignIn(self):
         self.SignIn.click()              

            # method to validate Amazon logo

    def validateAmazonLogo(self):
        expect(self.amazonLogo).to_be_visible(timeout=20000)

        
    def validatePageTitle(self,page):
        (self.page)=(page.locator('//title[text()="Amazon.com. Spend less. Smile more."]'))

# method to validate search box visibility

    def validateSearchBoxVisibility(self):
        expect(self.searchBox).to_be_visible(timeout=20000)

# method to validate cart Icon visibility

    def validateCartIconVisibility(self):
        expect(self.cartIcon).to_be_visible(timeout=20000)        