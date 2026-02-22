import pytest
from utils.driver_factory import get_driver
from pages.chat_page import ChatPage

@pytest.fixture(scope="session")
def driver():
    driver = get_driver()
    yield driver
    driver.quit()


@pytest.fixture
def chat_page(driver):
    return ChatPage(driver)
