import csv
import time

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pagesObjects.manage_pages import BasePages as basep
from utilities import xmlUtils
from extensions.ui_actions import Actions as act
from extensions.verifications import Verifications as verif


class CareersFlow:

    def __init__(self, driver, logger, action):
        self.driver = driver
        self.logger = logger
        self.action = action

    @allure.step("Search a position in Israel - R&D")
    def search_position(self):
        basep.get_careers_page(self).click_on_careers()
        basep.get_careers_page(self).click_on_location()
        basep.get_careers_page(self).set_country()
        basep.get_careers_page(self).click_on_departement()
        basep.get_careers_page(self).set_departement()
        basep.get_careers_page(self).click_on_go()
        time.sleep(2)

    @allure.step("Open the temporary QA's position")
    def open_temporary_QA_position(self):
        basep.get_careers_page(self).click_on_careers()
        basep.get_careers_page(self).fill_search_position_field("SW QA Engineer")
        basep.get_careers_page(self).click_on_go()
        act.page_down(self)
        basep.get_careers_page(self).click_on_arrow()

    @allure.step("Apply without resume")
    def apply_position_without_resume(self, firstname, lastname, mail, phone):
        CareersFlow.open_temporary_QA_position(self)
        # time.sleep(2)
        basep.get_qa_position_page(self).click_on_apply()
        # time.sleep(2)
        basep.get_qa_position_page(self).switch_to_iframe()
        basep.get_qa_position_page(self).fill_firstname_field(firstname)
        basep.get_qa_position_page(self).fill_lastname_field(lastname)
        basep.get_qa_position_page(self).fill_email_field(mail)
        basep.get_qa_position_page(self).fill_phone_field(phone)
        basep.get_qa_position_page(self).click_on_submit()

    @allure.step("Apply")
    def apply(self, firstname, lastname, mail, phone):
        CareersFlow.open_temporary_QA_position(self)
        basep.get_qa_position_page(self).click_on_apply()
        basep.get_qa_position_page(self).switch_to_iframe()
        basep.get_qa_position_page(self).fill_firstname_field(firstname)
        basep.get_qa_position_page(self).fill_lastname_field(lastname)
        basep.get_qa_position_page(self).fill_email_field(mail)
        basep.get_qa_position_page(self).fill_phone_field(phone)
        act.upload_file(self, xmlUtils.get_data("Resume"))
        basep.get_qa_position_page(self).click_on_submit()

    @allure.step("Apply failed")
    def apply_missing_value_ddt(self):
        self.path = xmlUtils.get_data('FailSubmit')
        with open(self.path, 'r') as file:
            reader = csv.DictReader(file)
            count = 1
            for row in reader:
                self.firstname = row['firstname']
                self.lastname = row['lastname']
                self.mail = row['mail']
                self.phone = row['phone']
                self.testname = row['testname']
                self.result = row['result']
                CareersFlow.apply(self, self.firstname, self.lastname, self.mail, self.phone)
                time.sleep(2)
                verif.verify_text_in_page_testname(self, self.result, self.testname)
                time.sleep(2)
                act.switch_to_default(self)
                basep.get_qa_position_page(self).click_on_close_window()
                time.sleep(2)
                count += 1




