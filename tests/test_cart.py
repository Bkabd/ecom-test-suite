from selenium.webdriver.common.by import By
from .test_login import login

def test_add_to_cart(browser):
    # Login first
    login(browser, "standard_user", "secret_sauce")
    # Add backpack to cart
    add_btn = browser.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
    add_btn.click()
    cart_badge = browser.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert cart_badge.text == "1"

def test_remove_from_cart(browser):
    login(browser, "standard_user", "secret_sauce")
    # ensure add then remove
    browser.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
    browser.find_element(By.ID, "shopping_cart_container").click()
    # remove
    browser.find_element(By.ID, "remove-sauce-labs-bike-light").click()
    # no badge after removal
    badges = browser.find_elements(By.CLASS_NAME, "shopping_cart_badge")
    assert len(badges) == 0
