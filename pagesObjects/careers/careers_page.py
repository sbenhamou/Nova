'''It contains all the webelements and methods for this pages'''
import time
from selenium.webdriver.common.by import By
from extensions.ui_actions import Actions as act


class Careers:

    """ Locators """
    careers_btn = (By.LINK_TEXT, "Careers")
    search_position_field = (By.ID, "freetext")
    location_field = (By.XPATH, "//div[normalize-space()='Location']")
    departement_field = (By.XPATH, "//div[normalize-space()='Department']")
    go_btn = (By.ID, "careerSubmitButton")
    arrow = (By.XPATH, "//img[@alt='circle-with-arrow']")


    def __init__(self, driver, logger):
        self.logger = logger
        self.driver = driver

    def get_careers_btn(self):
        return self.driver.find_element(*Careers.careers_btn)

    def get_search_position_field(self):
        return self.driver.find_element(*Careers.search_position_field)

    def get_location_field(self):
        return self.driver.find_element(*Careers.location_field)

    def get_departement_field(self):
        return self.driver.find_element(*Careers.departement_field)

    def get_go_button(self):
        return self.driver.find_element(*Careers.go_btn)

    def get_arrow(self):
        return self.driver.find_element(*Careers.arrow)

    def click_on_careers(self):
        act.implicitly_wait(self, 10)
        act.click(self, Careers.get_careers_btn(self))

    def fill_search_position_field(self, txt):
        act.implicitly_wait(self, 10)
        act.fill_text(self, Careers.get_search_position_field(self), txt)

    def click_on_location(self):
        act.implicitly_wait(self, 10)
        act.click(self, Careers.get_location_field(self))

    def click_on_departement(self):
        act.implicitly_wait(self, 10)
        act.click(self, Careers.get_departement_field(self))

    def click_on_go(self):
        act.implicitly_wait(self, 10)
        act.click(self, Careers.get_go_button(self))

    def set_country(self, country="Israel"):
        act.implicitly_wait(self, 10)
        act.click(self, self.driver.find_element(By.XPATH, '//input[@id= "' + country + '"]'))
        # time.sleep(1)

    def set_departement(self, departement="Research & Development"):
        act.implicitly_wait(self, 10)
        act.click(self, self.driver.find_element(By.XPATH, '//input[@id="' + departement + '"]'))

    def click_on_arrow(self):
        act.implicitly_wait(self, 10)
        act.click(self, Careers.get_arrow(self))






