import xml.etree.ElementTree as ET


def get_data(nodeName):
    root = ET.parse('C:\\Automation\\Nova\\Configurations\\configuration.xml').getroot()
    return root.find(".//" + nodeName).text