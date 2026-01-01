import allure, time
import pytest
from testCases.conftest import Test_CommonOps
from pagesObjects.manage_pages import BasePages as basep
from workflows.manage_flows import BaseFlows as basef
from extensions.verifications import Verifications as verif
from utilities import xmlUtils


class Test_Nova_Dashboard(Test_CommonOps):

    global url, logger

    @allure.title("Get Nova's site")
    @allure.description("This test verifies the opening of Nova's website")
    @pytest.mark.sanity
    @pytest.mark.regression
    def test_01_open_nova_website(self, setup):
        self.logger.info("TESTS DASHBOARD")
        self.logger.info("** BEGIN: Test the opening of Nova's website")
        self.driver = setup
        basep.get_nova_page(self).click_on_x_cookies()
        time.sleep(2)
        verif.verify_is_displayed(self, basep.get_nova_page(self).get_nova_logo(), "Nova's page html")
        self.logger.info("** END: Test the opening of Nova's website")

    @allure.title("Search field")
    @allure.description("This test verifies the search field")
    @pytest.mark.sanity
    @pytest.mark.regression
    def test_02_search_field(self, setup):
        self.logger.info("** BEGIN: Test the search field")
        self.driver = setup
        basef.get_dash_flow(self).search_flow()
        time.sleep(1)
        verif.verify_text(self, basep.get_nova_page(self).get_txt_of_results_search(), xmlUtils.get_data('Search_Field'), "Search field")
        self.logger.info("** END: Test the search field")

    @allure.title("Navigation to LinkedIn")
    @allure.description("This test verifies navigation to LinkedIn Nova's page")
    @pytest.mark.regression
    def test_03_navigation_to_linkedIn(self, setup):
        self.logger.info("** BEGIN: Test the navigation to LinkedIn Nova's page")
        self.driver = setup
        basef.get_dash_flow(self).open_linkedIn()
        time.sleep(1)
        verif.verify_url(self, "https://www.linkedin.com/company/nova-ltd./",
                         "Nova's linkedIn page")
        self.logger.info("** END:Test the navigation to LinkedIn Nova's page")
        self.logger.info("******************************")


