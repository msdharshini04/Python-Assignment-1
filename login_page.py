from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = "#userEmail"
        self.password_input = "#userPassword"
        self.login_button = "#login"

    def login(self, username: str, password: str) -> None:
        self.page.fill(self.username_input, username)
        self.page.fill(self.password_input, password)
        self.page.click(self.login_button)