import allure
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from testCases.conftest import Test_CommonOps


class Actions(Test_CommonOps):

    # initialize the class
    def __init__(self, driver, action, logger):
        self.driver = driver
        self.action = action
        self.logger = logger

    '''
        Methods get_element(s)_by:
        =============================
        These methods don't be used but notified here because exist.
        They appear without comment and allure.step 
    '''

    def get_element(self, *locator):
        return self.driver.find_element(*locator)

    def get_elements(self, *locator):
        return self.driver.find_elements(*locator)

    def get_element_by_id(self, locator):
        return self.driver.find_element(By.ID, locator)

    def get_elements_by_id(self, locator):
        return self.driver.find_elements(By.ID, locator)

    def get_element_by_name(self, locator):
        return self.driver.find_element(By.NAME, locator)

    def get_elements_by_name(self, locator):
        return self.driver.find_elements(By.NAME, locator)

    def get_element_by_class_name(self, locator):
        return self.driver.find_element(By.CLASS_NAME, locator)

    def get_elements_by_class_name(self, locator):
        return self.driver.find_elements(By.CLASS_NAME, locator)

    def get_element_by_tag_name(self, locator):
        return self.driver.find_element(By.TAG_NAME, locator)

    def get_elements_by_tag_name(self, locator):
        return self.driver.find_elements(By.TAG_NAME, locator)

    def get_element_by_link_text(self, locator):
        return self.driver.find_element(By.LINK_TEXT, locator)

    def get_elements_by_link_text(self, locator):
        return self.driver.find_elements(By.LINK_TEXT, locator)

    def get_element_by_partial_link_text(self, locator):
        return self.driver.find_element(By.PARTIAL_LINK_TEXT, locator)

    def get_elements_by_partial_link_text(self, locator):
        return self.driver.find_elements(By.PARTIAL_LINK_TEXT, locator)

    def get_element_by_css_selector(self, locator):
        return self.driver.find_element(By.CSS_SELECTOR, locator)

    def get_elements_by_css_selector(self, locator):
        return self.driver.find_elements(By.CSS_SELECTOR, locator)

    def get_element_by_xpath(self, locator):
        return self.driver.find_element(By.XPATH, locator)

    def get_elements_by_xpath(self, locator):
        return self.driver.find_elements(By.XPATH, locator)

    '''
       Controllers methods:
       ====================
    '''

    # click on a webelement
    @allure.step("Click on the Webelement")
    def click(self, element: WebElement):
        element.click()

    # clear a webelement's field
    @allure.step("Clear the field")
    def clear(self, element: WebElement):
        element.clear()

    # submit a template on a webelement
    @allure.step("Submit")
    def submit(self, element: WebElement):
        element.submit()

    # fill a webelement's field
    @allure.step("Fill the field")
    def fill_text(self, element: WebElement, text):
        element.send_keys(text)

    # get the webelement's field text
    @allure.step("Get the text of the field")
    def get_text(self, element: WebElement):
        return element.text

    # get the webelement's value
    @allure.step("Get the value of the field")
    def get_value(self, element: WebElement):
        return element.get_attribute("value")

    # select option from Drop Down List using visible text
    @allure.step("Select option from Combobox using visible text: {0}")
    def select_by_visible_text(self, element: WebElement, text):
        Select(element).select_by_visible_text(text)

    # select option from Drop Down List using index
    @allure.step("Select option from Combobox using index i: {0}")
    def select_by_index(self, element: WebElement, i):
        Select(element).select_by_index(i)

    # select option from Drop Down List using value
    @allure.step("Select option from Combobox value: {0}")
    def select_by_value(self, element: WebElement, text):
        Select(element).select_by_value(text)

    # upload a file using a webelement
    @allure.step("Upload a file")
    def upload_file_on_webelement(self, element: WebElement, path):
        element.send_keys(path)

    # press ENTER on a webelement
    @allure.step("Press ENTER")
    def press_enter(self, element: WebElement):
        element.send_keys(Keys.RETURN)

    '''
        Methods on driver:
        ==================
    '''

    # close current tab
    @allure.step("Close the current tab")
    def close(self):
        self.driver.close()

    '''
    Methods on javascript alerts:
    =============================
        alert = driver.switch_to.alert
    '''

    # accept the javascript alert
    @allure.step("Accept the popup alert")
    def accept_alert(self):
        self.driver.switch_to_alert().accept()

    # dismiss the javascript alert
    @allure.step("Dismiss the popup alert")
    def dismiss_alert(self):
        self.driver.switch_to_alert().dismiss()

    # get the alert's text
    @allure.step("Get the text of the alert")
    def get_text_popup(self):
        return self.driver.switch_to.alert.text

    # fill the popup's text field
    @allure.step("Fill the field of the popup")
    def fill_popup_field(self, text):
        self.driver.switch_to.alert.send_keys(text)

    '''
        Methods on iFrame Windows:
        ==========================

        One iFrame:
        ----------
        <iframe src="test.html" id="frm1">
            iframe = driver.find_element(By.ID, "frm1")

            driver.switch_to.frame(iframe)  
            or:
            driver.switch_to.frame(index) ---> driver.switch_to.frame(0)
            or:
            driver.switch_to.frame(id or name) ----> driver.switch_to.frame("frm1") 

        2 iFrames:
        ----------    
             ifrm1 = driver.switch_to.frame("frm1") 
             ifrm2 = ifrm1.driver.switch_to.frame("frm2")           

    '''
    # switch to iframe
    @allure.step("Switch to iframe")
    def switch_to_iframe(self, element: WebElement):
        self.driver.switch_to.frame(element)

    # switch to the main html page
    @allure.step("Switch to the  main html page")
    def switch_to_default(self):
        self.driver.switch_to.default_content()

    # switch to the parent frame
    @allure.step("Switch to the parent frame")
    def switch_to_parent(self):
        self.driver.switch_to.parent_frame()

    '''
       Switch to new window opened and return to Main
       ----------------------------------------------        
       handles = self.driver.window_handles
       self.driver.switch_to.window(handles[1])
       "actions:"
       self.driver.find_element(By, ....)...
       self.driver.close()
       self.driver.switch_to.window(handles[0])
    '''

    # get

    # get new window opened
    @allure.step("Get new window opened")
    def get_new_window(self):
        new_tab = self.driver.window_handles
        return self.driver.switch_to.window(new_tab[1])

    # get window handle opened
    @allure.step("Get window handle")
    def get_window_handle(self):
        return self.driver.current_window_handle()

    # get windows handles opened
    @allure.step("Get windows handles opened")
    def get_windows_handles_opened(self):
        return self.driver.window_handles()

    # switch to window using windHandle
    @allure.step("Switch to window using windHandle")
    def switch_to_window(self, winHandle):
        self.driver.switch_to.window(winHandle)

    '''
        Synchronization:
        ----------------
        ----> from Python
            Primitive : time.sleep(5)  
        ----> from Selenium
            Page Load Timeout  (JS command : window.onload, every 0.5s) ---> wait the page
            Implicitly Wait (for find_element or find_elements) check the DOM every 0.5s, define once time in the beginning of the tests
            Explicitly Wait :
                EC.presence_of_element_located(By.ID, locator)
                EC.element_to_be_clickable(By.ID, locator)
                EC.title_is
                EC.title_contains
                EC.visibility_of_element_located
                EC.visibility_of
                EC.presence_of_all_elements_located
                EC.text_to_be_present_in_element
                EC.text_to_be_present_in_element_value
                EC.frame_to_be_available_and_switch_to_it
                EC.invisibility_of_element
                EC.element_to_be_selected
                EC.element_located_to_be_selected
                EC.alert_is_present                
    '''

    # wait for te page load during {time} seconds maximum
    @allure.step("Wait for te page load, number maximal of second:{0}")
    def page_load(self, time):
        self.driver.set_page_load_timeout(time)

    # wait for {time} seconds
    @allure.step("Wait for, number maximal of second:{0}")
    def implicitly_wait(self, time):
        self.driver.implicitly_wait(time)

    # wait for the presence of a webelement during {time} seconds maximum
    @allure.step("Wait for presence of the webelement, number maximal of second:{0}")
    def explicitly_wait(self, *locator, time):
        element_present = EC.presence_of_element_located(*locator)
        WebDriverWait(self.driver, time).until(element_present)

    # wait for text is present within the element
    @allure.step("Wait for text: {1} is present within the element, number maximal of second:{0}")
    def verify_text(self, *locator, time, text):
        return WebDriverWait(self.driver, time).until(EC.text_to_be_present_in_element(*locator), text)

    '''
       Methods explicity_wait_by:
       =============================
       These methods don't be used but notified here because exist.
       They appear without comment and allure.step 
    '''

    def explicitly_wait_byID(self, locator):
        WebDriverWait(self.driver, 100).until(EC.presence_of_element_located((By.ID, locator)))

    def explicitly_wait_byNAME(self, driver, locator, time):
        WebDriverWait(driver, time).until(EC.presence_of_element_located((By.NAME, locator)))

    def explicitly_wait_byTAGNAME(self, driver, locator, time):
        WebDriverWait(driver, time).until(EC.presence_of_element_located((By.TAG_NAME, locator)))

    def explicitly_wait_byCLASSNAME(self, driver, locator, time):
        WebDriverWait(driver, time).until(EC.presence_of_element_located((By.CLASS_NAME, locator)))

    def explicitly_wait_byLINK(self, locator, time):
        WebDriverWait(self.driver, time).until(EC.presence_of_element_located((By.LINK_TEXT, locator)))

    def explicitly_wait_byPARTIALLINK(self, locator, time):
        WebDriverWait(self.driver, time).until(EC.presence_of_element_located((By.PARTIAL_LINK_TEXT, locator)))

    def explicitly_wait_byXPATH(self, locator, time):
        WebDriverWait(self.driver, time).until(EC.presence_of_element_located((By.XPATH, locator)))

    def explicitly_wait_visibility(self, *locator, time):
        WebDriverWait(self.driver, time).until(EC.visibility_of_element_located(*locator))

    def explicitly_wait_visibility_byID(self, locator, time):
        WebDriverWait(self.driver, time).until(EC.visibility_of_element_located((By.ID, locator)))
        # WebDriverWait(self.driver, 60).until(EC.visibility_of_element_located((By.ID, 'objGrafPosiInv')))

    def explicitly_wait_byCSS(self, locator, time):
        WebDriverWait(self.driver, time).until(EC.presence_of_element_located((By.CSS_SELECTOR, locator)))

    '''
        ACTION
        ======

            Drag and Drop Interactions
            --------------------------   
            draggable or source = driver.find_element_by_id("Start")
            droppable or target = driver.find_element_by_id("End")
            action = ActionChains(driver)
            action.drag_and_drop(draggable, droppable).perform()

            Click and Hold
            ---------------
            # get element 
            element = driver.find_element_by_link_text("Courses")  
            # create action chain object
            action = ActionChains(driver)  
            # click and hold  the item
            action.click_and_hold(on_element = element)  
            # perform the operation
            action.perform()

            Select Multiple
            ---------------
            list1 = driver.find_elements_by_id("Test")
            action = ActionChains(driver) 
            action.click_and_hold(list1[0]).click_and_hold(list1[1]).click().perform()

            Double Click
            ------------
            dClick = driver.find_element_by_id("Test")
            action = ActionChains(driver) 
            action.double_click(dClick).perform()

            Right Click
            -----------
            image = driver.find_element_by_id("Test")
            action = ActionChains(driver) 
            action.context_click(image).perform()

            Choice Element of the Right Click
            ----------------------------------
            image = driver.find_element_by_id("Test")
            action = ActionChains(driver) 
            action.context_click(image).send_keys(Keys.ARROW_DOWN).send_keys(Keys.ARROW_DOWN).send_keys(Keys.RETURN).perform()

            Mouse Hover
            ------------
            action = ActionChains(driver) 
            elem1 = driver.find_elements_by_id("test1")
            elem2 = driver.find_elements_by_id("test2")
            action.move_to_element(elem1).move_to_element(elem2).click().perform()            

            ScrollTo(0, y)
            --------------
            driver.execute_script("window.scrollTo(0, 1200)")
    '''

    # drag and drop an item
    @allure.step("Drag and drop an item")
    def drag_N_drop(self, element1: WebElement, element2: WebElement):
        self.action.drag_and_drop(element1, element2).perform()

    # select multiple items from a list: in this case 2 items
    @allure.step("Select 2 items from a list")
    def select_multiple(self, list, ind1, ind2):
        self.action.click_and_hold(list[ind1]).click_and_hold(list[ind2]).click().perform()

    # double click on a webelement
    @allure.step("Double click on the Webelement")
    def double_click(self, element: WebElement):
        self.action.double_click(element).perform()

    # right click on a webelement and choose the second item
    @allure.step("Right click on a webelement and choose the second item")
    def right_click_choose_element_2(self, element: WebElement):
        self.action.context_click(element).send_keys(Keys.ARROW_DOWN).send_keys(Keys.ARROW_DOWN).send_keys(
            Keys.RETURN).perform()

    # mouse hover and choose a item
    @allure.step("Mouse hover and choose a item")
    def mouse_hover(self, element1: WebElement, element2: WebElement):
        self.action.move_to_element(element1).move_to_element(element2).click().perform()

    # open the search tab
    @allure.step("Open the search tab")
    def press_search(self):
        self.action.key_down(Keys.CONTROL).send_keys('F').key_up(Keys.CONTROL).perform()

    # open the search tab
    @allure.step("Open the search tab")
    def press_left(self):
        self.action.send_keys(Keys.ARROW_LEFT).perform()

    '''
          Date Picker:
          ============
    '''

    # set date in date picker
    @allure.step("set the date in date picker")
    def set_date(self, element1: WebElement, element2: WebElement, num):
        element1.click()
        cells = element2.find_elements_by_tag_name("td")
        for cell in cells:
            if cell.text == num:
                cell.click()
                break

    '''
        Scrolling methods on the html page:
        =======================================
    '''

    # Scroll to a position : y
    @allure.step("Scroll to the position y:{0}")
    def scroll_to(self, y):
        self.driver.execute_script("window.scrollTo(0, " + str(y) + ");")

    # Scroll by a position : y
    @allure.step("Scroll by the position y:{0}")
    def scroll_by(self, y):
        self.driver.execute_script("window.scrollBy(0, " + str(y) + ");")

    # Go down page
    @allure.step("Go down page")
    def page_down(self):
        body = self.driver.find_element(By.CSS_SELECTOR, 'body')
        body.send_keys(Keys.PAGE_DOWN)

    # Go end page
    @allure.step("Go end page")
    def page_end(self):
        body = self.driver.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.END)

    def scrollDown(self):
        body = self.driver.find_element(By.XPATH, '/html/body')
        body.click()
        self.action.send_keys(Keys.PAGE_DOWN).perform()

    # Go up page
    @allure.step("Go up page")
    def page_up(self):
        self.driver.find_element(By.NAME, 'html').send_keys(Keys.PAGE_UP)

    '''
        Another useful Methods:
        =======================
    '''

    # get html source
    @allure.step("Get page source html")
    def get_source_page(self):
        print(type(self.driver.page_source))
        return self.driver.page_source

    # upload a file: generic method
    @allure.step("Upload a file")
    def upload_file(self, path):
        self.driver.find_element(By.XPATH, "//input[@type='file']").send_keys(path)

    # get the message of the body
    @allure.step("Get the boby's message")
    def getMessageBody(self):
        return self.driver.find_element(By.TAG_NAME, "body").text

    # capture a screenshot
    @allure.step("Give the screenshot, name:{0}")
    def save_screenshot(self, name):
        self.driver.get_screenshot_as_file(".\\Screenshots\\" + name + ".png")

    # attach the screenshot to the allure report
    @allure.step("Attach the screenshot to the allure report")
    def attach_file(self, name):
        self.driver.get_screenshot_as_file("C:\\Automation\\Nova\\Screenshots\\" + name + ".png")
        allure.attach.file("C:\\Automation\\Nova\\Screenshots\\" + name + ".png",
                           attachment_type=allure.attachment_type.PNG)

    # print all attributes of a WebElement
    # @allure.step("Print all attributes of a WebElement)
    def print_attributes_webelement(self, element: WebElement):
        all_attributes = element.get_property("attributes")
        # Print all attributes
        for attribute in all_attributes:
            attribute_name = attribute["name"]
            attribute_value = element.get_attribute(attribute_name)
            print(f"{attribute_name}: {attribute_value}")

        # Attendre que le texte apparaisse dans un élément spécifique

    @allure.step("Attendre que le texte apparaisse dans un élément spécifique")
    def present_txt(self, *locator, text_to_check):
        element = WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(*locator, text_to_check))
        return element

    # Attendre que le texte apparaisse dans un élément spécifique
    @allure.step("Attendre que le texte apparaisse dans un élément spécifique")
    def present_txt_by_xpath(self, locator, text_to_check):
        element = WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element((By.XPATH, locator), text_to_check))
        return element
