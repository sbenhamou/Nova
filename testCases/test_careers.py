import allure, time
import pytest
from testCases.conftest import Test_CommonOps
from pagesObjects.manage_pages import BasePages as basep
from workflows.manage_flows import BaseFlows as basef
from extensions.verifications import Verifications as verif
from utilities import xmlUtils, fackerFillData


class Test_Careers(Test_CommonOps):

    global url, logger

    @allure.title("Find the temporary QA's position")
    @allure.description("This test verifies the presence of the temporary QA's position")
    @pytest.mark.sanity
    @pytest.mark.regression
    def test_01_find_QA_position(self, setup):
        self.logger.info("TESTS CAREERS")
        self.logger.info("** BEGIN: Test the presence of the temporary SW QA Engineer position")
        self.driver = setup
        basep.get_nova_page(self).click_on_x_cookies()
        time.sleep(2)
        basef.get_careers_flow(self).search_position()
        verif.verify_text_in_page_testname(self, "SW QA Engineer - Temporary for 6 monthsResearch & Development", "Temporary Qa's position in the page")
        self.logger.info("** END: Test the presence of the temporary SW QA Engineer position")

    # Test using facker: random values
    @allure.title("Failed Apply position (without resume)")
    @allure.description("This test verifies the apply application without resume")
    @pytest.mark.regression
    def test_02_apply_without_resume(self, setup):
        self.logger.info("** BEGIN: Test apply without resume")
        self.driver = setup
        basef.get_careers_flow(self).apply_position_without_resume(fackerFillData.get_firstname_facker(),
                                                                   fackerFillData.get_lastname_facker(),
                                                                   fackerFillData.get_email_facker(),
                                                                   fackerFillData.get_phone_facker())
        time.sleep(1)
        verif.verify_text_in_page_testname(self, "Resume is required", "Apply without resume")
        self.logger.info("** END: Test apply without resume")

    # Test using DataDriven (file Data.csv)
    @allure.title("Failed Apply position (one value missing)")
    @allure.description("This test verifies the failed apply application (one value missing)")
    @pytest.mark.regression
    def test_03_TDD_faild_apply(self, setup):
        self.logger.info("** BEGIN: DDT: Test the failed apply application (one value missing)")
        self.driver = setup
        basef.get_careers_flow(self).apply_missing_value_ddt()
        self.logger.info("** END: DDT: Test the failed apply application (one value missing)")


