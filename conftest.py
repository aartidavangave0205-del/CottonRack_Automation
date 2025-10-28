import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="class")
def setup(request):
    print("\n--- Launching browser ---")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    driver.get("https://cottonrack.com/")
    driver.implicitly_wait(10)

    request.cls.driver = driver  # ✅ attaches driver to the test class
    yield
    print("\n--- Closing browser ---")
    driver.quit()
s="hello"
rev=""
    i in s:
