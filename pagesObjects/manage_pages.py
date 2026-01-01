'''This class is the parent of all objects pages'''
'''It contains all the generic methods and utilities for all the pages'''

from pagesObjects.dashboard.dash_page import Dashboard
from pagesObjects.careers.careers_page import Careers
from pagesObjects.careers.temporary_qa_page import QaPosition


class BasePages:

    """Base class to initialize the base page that will be called from all pages"""
    def __init__(self, driver, logger):
        self.driver = driver
        self.logger = logger

    def get_nova_page(self):
        dash = Dashboard(self.driver, self.logger)
        return dash

    def get_careers_page(self):
        careers = Careers(self.driver, self.logger)
        return careers

    def get_qa_position_page(self):
        qap = QaPosition(self.driver, self.logger)
        return qap