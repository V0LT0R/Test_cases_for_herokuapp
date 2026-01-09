import pytest
from utils.driver_factory import create_driver


@pytest.fixture
def driver():
    d = create_driver(headless=False, implicit_wait_sec=5)  # ✅ implicit wait
    yield d
    d.quit()
