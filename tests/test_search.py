from selenium.webdriver.common.by import By
from .test_login import login

def test_product_search_and_details(browser):
    login(browser, "standard_user", "secret_sauce")
    # get product titles
    titles = browser.find_elements(By.CLASS_NAME, "inventory_item_name")
    assert len(titles) > 0
    # click first product and verify product page
    first_title = titles[0].text
    titles[0].click()
    product_title = browser.find_element(By.CLASS_NAME, "inventory_details_name").text
    assert first_title == product_title
