'''This class is the parent of all flows pages'''
'''It contains all the generic methods and utilities for all the pages'''

from workflows.dashboard_flow import DashFlow
from workflows.careers_flow import CareersFlow

class BaseFlows:

    """Base class to initialize the base page that will be called from all pages"""
    def __init__(self, driver, logger, action):
        self.driver = driver
        self.logger = logger
        self.action = action

    def get_dash_flow(self):
        dashf = DashFlow(self.driver, self.logger, self.action)
        return dashf

    def get_careers_flow(self):
        carf = CareersFlow(self.driver, self.logger, self.action)
        return carf