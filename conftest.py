import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

@pytest.fixture
def driver():
    service = Service(log_output="chromedriver.log")
    driver = webdriver.Chrome(service=service)
    yield driver
    driver.quit()