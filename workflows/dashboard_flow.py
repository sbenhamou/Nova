import csv
import time

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pagesObjects.manage_pages import BasePages as basep
from utilities import xmlUtils
from extensions.ui_actions import Actions as act


class DashFlow:

    def __init__(self, driver, logger, action):
        self.driver = driver
        self.logger = logger
        self.action = action

    @allure.step("Search on Nova's website")
    def search_flow(self):
        time.sleep(2)
        basep.get_nova_page(self).click_on_loop()
        basep.get_nova_page(self).fill_search_field(xmlUtils.get_data('Search_Field'))
        act.press_enter(self, basep.get_nova_page(self).get_search_field())
        time.sleep(2)

    @allure.step("Opening the Nova's LinkedIn page")
    def open_linkedIn(self):
        time.sleep(2)
        act.scrollDown(self)
        basep.get_nova_page(self).click_on_linkedin()
        self.driver.switch_to.window(self.driver.window_handles[1])
        print(self.driver.current_url)