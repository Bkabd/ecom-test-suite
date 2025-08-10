from selenium.webdriver.common.by import By

BASE = "https://www.saucedemo.com/"

def login(driver, username, password):
    driver.get(BASE)
    driver.find_element(By.ID, "user-name").clear()
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()

def test_valid_login(browser):
    login(browser, "standard_user", "secret_sauce")
    assert "inventory" in browser.current_url

def test_invalid_login(browser):
    login(browser, "bad_user", "bad_pass")
    err = browser.find_element(By.CSS_SELECTOR, "h3[data-test='error']")
    assert "Epic sadface" in err.text
