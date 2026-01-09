from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains
from .base_page import BasePage


class HerokuDropdownPage(BasePage):
    URL = "https://the-internet.herokuapp.com/dropdown"
    DROPDOWN = (By.ID, "dropdown")

    def select_option_by_text(self, text: str):
        el = self.wait_visible(self.DROPDOWN)
        Select(el).select_by_visible_text(text)

    def selected_text(self) -> str:
        el = self.driver.find_element(*self.DROPDOWN)
        return Select(el).first_selected_option.text


class HerokuHoversPage(BasePage):
    URL = "https://the-internet.herokuapp.com/hovers"
    # CSS selector
    FIRST_AVATAR = (By.CSS_SELECTOR, ".figure:nth-of-type(1) img")
    FIRST_CAPTION = (By.CSS_SELECTOR, ".figure:nth-of-type(1) .figcaption h5")

    def hover_first_avatar(self):
        avatar = self.wait_visible(self.FIRST_AVATAR)
        ActionChains(self.driver).move_to_element(avatar).perform()

    def first_caption_text(self) -> str:
        return self.wait_visible(self.FIRST_CAPTION).text


class HerokuDragDropPage(BasePage):
    URL = "https://the-internet.herokuapp.com/drag_and_drop"

    # XPath selectors
    BOX_A = (By.XPATH, "//div[@id='column-a']")
    BOX_B = (By.XPATH, "//div[@id='column-b']")

    def drag_a_to_b(self):
        a = self.wait_visible(self.BOX_A)
        b = self.wait_visible(self.BOX_B)
        ActionChains(self.driver).drag_and_drop(a, b).perform()

    def header_a(self) -> str:
        return self.driver.find_element(By.CSS_SELECTOR, "#column-a header").text

    def header_b(self) -> str:
        return self.driver.find_element(By.CSS_SELECTOR, "#column-b header").text


class HerokuDynamicLoadingPage(BasePage):
    URL = "https://the-internet.herokuapp.com/dynamic_loading/1"

    START_BTN = (By.CSS_SELECTOR, "#start button")
    FINISH_TEXT = (By.CSS_SELECTOR, "#finish h4")

    def start_loading(self):
        self.wait_clickable(self.START_BTN).click()
