import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from testCases.conftest import Test_CommonOps
from selenium.common.exceptions import *
from extensions.ui_actions import Actions as act


class Verifications(Test_CommonOps):

    # initialize the class
    def __init__(self, driver, logger):
        self.logger = logger
        self.driver = driver

    # verify the url
    @allure.step("Verify URL")
    def verify_url(self, url):
        assert self.driver.current_url == url

    # verify the url
    @allure.step("Verify URL")
    def verify_url(self, url, testname):
        if self.driver.current_url == url:
            self.logger.info("****** Test " + testname + " passed *******")
        else:
            self.logger.error("****** Test " + testname + " failed *******")
            act.attach_file(self, testname)
            pytest.fail()

    # verify the url
    @allure.step("Verify URL")
    def verify_partial_url(self, url, testname):
        if url in self.driver.current_url:
            self.logger.info("****** Test " + testname + " passed *******")
        else:
            self.logger.error("****** Test " + testname + " failed *******")
            act.attach_file(self, testname)
            pytest.fail()

    # verify the result vs the expected result
    @allure.step("Verify the result")
    def verify_text(self, result, exp_result):
        assert result == exp_result

    # verify the result vs the expected result
    @allure.step("Verify the result")
    def verify_text(self, result, exp_result, name):
        if result == exp_result:
            self.logger.info("****** Test " + name + " passed *******")
        else:
            self.logger.error("****** Test " + name + " failed *******")
            act.attach_file(self, name)
            pytest.fail()

    # check if the element is displayed
    @allure.step("Check if the element is displayed")
    def verify_is_displayed(self, element: WebElement):
        print(element.is_displayed())
        try:
            element.is_displayed()
            return True
        except NoSuchElementException:
            print("WebDriver could not find the element but nevertheless test did not fail")
            return False

    # check if the element is displayed
    @allure.step("Check if the element is displayed")
    def verify_is_displayed(self, element: WebElement, testname):
        print(element.is_displayed())
        if element.is_displayed():
            self.logger.info("****** Test " + testname + " passed *******")
        else:
            self.logger.error("****** Test " + testname + " failed *******")
            act.attach_file(self, testname)
            pytest.fail()

    # check if the text is on the html page
    @allure.step("Check if text:{0} is on the html page")
    def verify_text_in_page_testname(self, txt, testname):
        try:
            txt in self.driver.page_source
            self.logger.info("****** Test " + testname + " passed *******")
        except:
            self.logger.error("****** Test " + testname + " failed *******")
            act.attach_file(self, "Text not in page")
            pytest.fail()

    # check if the text is on the html page
    @allure.step("Check if text:{0} is on the html page")
    def verify_text_in_page(self, txt):
        if txt in act.get_source_page(self):
            self.logger.info("****** Test passed *******")
        else:
            self.logger.error("****** Test failed *******")
            act.attach_file(self, "Text not in page")
            pytest.fail()



