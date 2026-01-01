'''It contains all the webelements and methods for this pages'''
import time
from selenium.webdriver.common.by import By
from extensions.ui_actions import Actions as act


class Dashboard:

    """ Locators """
    x_cookies = (By.XPATH, "//*[@id='cmplz-cookiebanner-container']/div/div[1]/div[3]")
    nova_logo = (By.XPATH, "//img[@class='style-svg site-header__logo-img']")
    loop_icon = (By.XPATH, "(//div[@class='search-form__container js-search-container'])[1]")
    search_field = (By.XPATH, "(//input[@class='search-form__input js-search-input'])[1]")
    linkedin_icon = (By.XPATH, "//a[@title='Linkedin Nova’s page']")
    results_txt = (By.XPATH, "//h1[1]/span[1]")

    def __init__(self, driver, logger):
        self.logger = logger
        self.driver = driver

    def get_x_cookies(self):
        return self.driver.find_element(*Dashboard.x_cookies)

    def get_nova_logo(self):
        return self.driver.find_element(*Dashboard.nova_logo)

    def get_loop_icon(self):
        return self.driver.find_element(*Dashboard.loop_icon)

    def get_search_field(self):
        return self.driver.find_element(*Dashboard.search_field)

    def get_linkedin_icon(self):
        return self.driver.find_element(*Dashboard.linkedin_icon)

    def get_results_txt(self):
        return self.driver.find_element(*Dashboard.results_txt)

    def click_on_x_cookies(self):
        act.implicitly_wait(self, 10)
        act.click(self, Dashboard.get_x_cookies(self))

    def click_on_nova_logo(self):
        act.implicitly_wait(self, 10)
        act.click(self, Dashboard.get_nova_logo(self))

    def click_on_loop(self):
        act.implicitly_wait(self, 10)
        act.click(self, Dashboard.get_loop_icon(self))
        # time.sleep(1)

    def click_on_linkedin(self):
        act.implicitly_wait(self, 10)
        act.click(self, Dashboard.get_linkedin_icon(self))
        time.sleep(1)

    def fill_search_field(self, txt):
        act.implicitly_wait(self, 10)
        act.fill_text(self, Dashboard.get_search_field(self), txt)
        time.sleep(1)

    def get_txt_of_results_search(self):
        act.implicitly_wait(self, 10)
        print(act.get_text(self, Dashboard.get_results_txt(self)))
        return act.get_text(self, Dashboard.get_results_txt(self))






