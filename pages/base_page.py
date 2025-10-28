from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10  # Default wait time in seconds

    # --- Common reusable methods ---

    def click(self, locator):
        """Click on a web element."""
        try:
            element = WebDriverWait(self.driver, self.timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
        except TimeoutException:
            print(f"Element not clickable: {locator}")

    def send_keys(self, locator, text):
        """Type text into an input field."""
        try:
            element = WebDriverWait(self.driver, self.timeout).until(
                EC.presence_of_element_located(locator)
            )
            element.clear()
            element.send_keys(text)
        except TimeoutException:
            print(f"Element not found: {locator}")

    def get_text(self, locator):
        """Get text from a web element."""
        try:
            element = WebDriverWait(self.driver, self.timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return element.text
        except TimeoutException:
            print(f"Element not visible: {locator}")
            return None

    def get_title(self):
        """Get the current page title."""
        return self.driver.title

    def is_visible(self, locator):
        """Check if element is visible."""
        try:
            WebDriverWait(self.driver, self.timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
