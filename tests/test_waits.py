from selenium.webdriver.common.by import By
from utils.waits import explicit_wait, fluent_wait
from pages.herokuapp_pages import HerokuDynamicLoadingPage


def test_explicit_wait_dynamic_loading(driver):
    page = HerokuDynamicLoadingPage(driver)
    page.open(HerokuDynamicLoadingPage.URL)

    page.start_loading()
    text = explicit_wait(driver, (By.CSS_SELECTOR, "#finish h4"), timeout=15).text
    assert "Hello World!" in text


def test_fluent_wait_dynamic_loading(driver):
    page = HerokuDynamicLoadingPage(driver)
    page.open(HerokuDynamicLoadingPage.URL)

    page.start_loading()

    def finish_text_is_ready(d):
        el = d.find_element(By.CSS_SELECTOR, "#finish h4")
        return el.text if el.is_displayed() else False

    text = fluent_wait(driver, finish_text_is_ready, timeout=20, poll_frequency=0.2)
    assert "Hello World!" in text
