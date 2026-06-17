from playwright.sync_api import  Page
from login_page import LoginPage


def test_example(page : Page) :
    page.goto("https://rahulshettyacademy.com/client")

    login_page = LoginPage(page)
    login_page.login("msdharshini04@gmail.com", "Priya*04")

    print("Login method executed")

