from playwright.sync_api import sync_playwright

class Browser:
    def __init__(self):
        self.pw = sync_playwright().start()
        # 🔥 Меняем на Firefox
        self.browser = self.pw.firefox.launch(headless=False)  # headless=True — невидимый
        self.page = self.browser.new_page()
        # Стартовая страница
        self.page.goto("https://www.google.com")

    def click(self, selector):
        self.page.click(selector)

    def type(self, selector, text):
        self.page.fill(selector, text)

    def scroll(self, direction):
        self.page.mouse.wheel(0, 1500 if direction == "down" else -1500)

    def screenshot(self):
        path = "state.png"
        self.page.screenshot(path=path)
        return path
