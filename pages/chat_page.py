import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage


class ChatPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

        # ✅ Instance-level (guaranteed)
        self.RESPONSE_MESSAGES = (
            By.CSS_SELECTOR,
            "div.chat-message.bot, div.ai-message"
        )

        self.INPUT_BOX = (By.CSS_SELECTOR, "textarea")

    def enter_message(self, message):
        self.type_text(self.INPUT_BOX, message)

    def send_message(self):
        self.driver.find_element(*self.INPUT_BOX).send_keys("\n")

    def get_latest_response(self, timeout=120):
        last_text = ""
        print("DEBUG: trying to find response elements...")
        print(self.driver.find_elements(*self.RESPONSE_MESSAGES))

        def response_has_text(driver):
            messages = driver.find_elements(*self.RESPONSE_MESSAGES)
            if not messages:
                return False

            text = messages[-1].text.strip()
            if text and text != last_text:
                return text
            return False

        return WebDriverWait(self.driver, timeout, poll_frequency=1).until(response_has_text)
