'''It contains all the webelements and methods for this pages'''
from selenium.webdriver.common.by import By
from extensions.ui_actions import Actions as act


class QaPosition:

    """ Locators """
    apply_btn = (By.ID, "applyBtn-2")
    iframe_id = (By.ID, "iFrameResizer0")
    firstname_field = (By.ID, "inputFirstName")
    lastname_field = (By.ID, "inputLastName")
    email_field = (By.ID, "inputEmail")
    phone_field = (By.ID, "inputTel")
    submit_btn = (By.XPATH, "//button[@class='applyButton brandColoredButton']")
    close_btn = (By.ID, 'closeBtn')

    def __init__(self, driver, logger):
        self.logger = logger
        self.driver = driver

    def get_apply_btn(self):
        return self.driver.find_element(*QaPosition.apply_btn)

    def get_firstname_field(self):
        return self.driver.find_element(*QaPosition.firstname_field)

    def get_lastname_field(self):
        return self.driver.find_element(*QaPosition.lastname_field)

    def get_email_field(self):
        return self.driver.find_element(*QaPosition.email_field)

    def get_phone_field(self):
        return self.driver.find_element(*QaPosition.phone_field)

    def get_iframe_id(self):
        return self.driver.find_element(*QaPosition.iframe_id)

    def get_submit_button(self):
        return self.driver.find_element(*QaPosition.submit_btn)

    def get_close_btn(self):
        return self.driver.find_element(*QaPosition.close_btn)

    def click_on_apply(self):
        act.implicitly_wait(self, 10)
        act.click(self, QaPosition.get_apply_btn(self))

    def switch_to_iframe(self):
        act.switch_to_iframe(self, QaPosition.get_iframe_id(self))

    def fill_firstname_field(self, first_name):
        act.implicitly_wait(self, 10)
        act.fill_text(self, QaPosition.get_firstname_field(self), first_name)

    def fill_lastname_field(self, last_name):
        act.implicitly_wait(self, 10)
        act.fill_text(self, QaPosition.get_lastname_field(self), last_name)

    def fill_email_field(self, email):
        act.implicitly_wait(self, 10)
        act.fill_text(self, QaPosition.get_email_field(self), email)

    def fill_phone_field(self, phone):
        act.implicitly_wait(self, 10)
        act.fill_text(self, QaPosition.get_phone_field(self), phone)

    def click_on_submit(self):
        act.implicitly_wait(self, 10)
        act.click(self, QaPosition.get_submit_button(self))

    def click_on_close_window(self):
        act.implicitly_wait(self, 10)
        act.click(self, QaPosition.get_close_btn(self))








