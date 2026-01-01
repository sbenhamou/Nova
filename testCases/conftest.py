import pytest

from selenium import webdriver
from selenium.webdriver import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.service import Service as ChromeService


from utilities import xmlUtils
from utilities.customLogger import LogGen


class Test_CommonOps():

    global url
    url = xmlUtils.get_data("URL")

    @classmethod
    def setup_class(cls):
        global driver, browser
        print("\n")
        print("BEFORE EACH TEST CLASS")
        browser = xmlUtils.get_data("Browser")
        if browser.lower() == "chrome":
            driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        elif browser.lower() == "edge":
            driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
        elif browser.lower() == "firefox":
            service=FirefoxService(GeckoDriverManager().install())
            driver = webdriver.Firefox(service=service)
        else:
            print("Value of browser not correct.")
        cls.action = ActionChains(driver)
        cls.logger = LogGen.loggen()  # Logger

    @classmethod
    def teardown_class(cls):
        print("\n")
        print("AFTER EACH TEST CLASS")
        driver.quit()

    @pytest.fixture()
    def setup(self):
        driver.maximize_window()
        driver.implicitly_wait(10)
        driver.get(url)
        return driver

    def pytest_addoption(parser):  # This will get the value from CLI/hooks
        parser.addoption("--browser")

    @pytest.fixture()
    def browser(request):
        return request.config.getoption("--browser")

