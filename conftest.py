import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="session")
def browser():
    """Create a Chrome webdriver instance and quit after session."""
    opts = Options()
    # run headed so you can see it; for CI you can add --headless
    # opts.add_argument('--headless')
    opts.add_argument('--no-sandbox')
    opts.add_argument('--window-size=1280,800')

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=opts)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()
