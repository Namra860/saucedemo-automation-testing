from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_checkout(driver):

    wait = WebDriverWait(driver, 10)

    # Open website
    driver.get("https://www.saucedemo.com/")

    # Login
    wait.until(
        EC.presence_of_element_located((By.ID, "user-name"))
    ).send_keys("standard_user")

    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Wait for inventory page
    wait.until(EC.url_contains("inventory"))

    # Add backpack to cart
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )
    ).click()

    # Open cart
    wait.until(
        EC.element_to_be_clickable(
            (By.CLASS_NAME, "shopping_cart_link")
        )
    ).click()

    # Checkout button
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "checkout")
        )
    ).click()

    # Wait for checkout page
    wait.until(
        EC.presence_of_element_located(
            (By.ID, "first-name")
        )
    )

    # Enter customer details
    driver.find_element(By.ID, "first-name").send_keys("Namra")
    driver.find_element(By.ID, "last-name").send_keys("Khan")
    driver.find_element(By.ID, "postal-code").send_keys("462001")

    # Continue
    driver.find_element(By.ID, "continue").click()

    # Finish Order
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "finish")
        )
    ).click()

    # Verify order success
    success_message = wait.until(
        EC.presence_of_element_located(
            (By.CLASS_NAME, "complete-header")
        )
    ).text

    assert success_message == "Thank you for your order!"