from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    StaleElementReferenceException,
    ElementNotInteractableException,
    NoSuchElementException,
)


def explicit_wait(driver, locator, timeout: int = 10):
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))


def fluent_wait(driver, condition_fn, timeout: int = 15, poll_frequency: float = 0.3):
    ignored = (NoSuchElementException, StaleElementReferenceException, ElementNotInteractableException)
    wait = WebDriverWait(driver, timeout, poll_frequency=poll_frequency, ignored_exceptions=ignored)
    return wait.until(condition_fn)
