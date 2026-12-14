from playwright.sync_api import Page , expect

class ResultsPage:
    def __init__(self, page):
        self.resultsHeader = page.get_by_role("heading", name="Results", exact=True)

    def validateTheVisibilityOfResultText(self):
        expect(self.resultsHeader).to_be_visible(timeout=20000)