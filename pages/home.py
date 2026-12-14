from playwright.sync_api import Page , expect

class Homepage:
    def __init__(self, page):
        self.searchBox= page.get_by_role("searchbox", name="Search Amazon")
        self.goBtn = page.get_by_role("button", name="Go", exact=True)

#method to represent the action ( creating a constructor)

    def fillTheDataInSearchBox(self):
        self.searchBox.fill("iphone")       

#method to click on search go button

    def clcikOnGoBtn(self):
        self.goBtn.click()         