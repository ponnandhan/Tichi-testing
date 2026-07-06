import pytest
from selenium import webdriver
import time


@pytest.fixture
def driver():

    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver

    # Keep browser open for 30 seconds after test execution
    time.sleep(10)

    driver.quit()