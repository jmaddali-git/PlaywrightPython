from playwright.sync_api import Page , expect

class ResultsPage:
    def __init__(self, page):
        self.resultsHeader = page.get_by_role("heading", name="Results", exact=True)
        self.popularText = page.get_by_text("Popular Shopping Ideas")
        self.eligibilityOfFreeShipping = page.get_by_text("Eligible for Free Shipping")
        self.brandsText = (page.get_by_text("Brands", exact=True))
        self.priceText = (page.get_by_text("Price", exact=True))

    def validateTheVisibilityOfResultText(self):
        expect(self.resultsHeader).to_be_visible(timeout=20000)

    def validateTheVisibilityOfpopularText(self):
        expect(self.popularText).to_be_visible(timeout=20000)    

    def validateTheVisibilityOfEligibilityOfFreeShipping(self):
            expect(self.eligibilityOfFreeShipping).to_be_visible(timeout=20000)     

    def validateTheVisibilityOfBrands(self):
                expect(self.brandsText).to_be_visible(timeout=20000)   

    def validateTheVisibilityOfPrice(self):
                expect(self.priceText).to_be_visible(timeout=20000)                     