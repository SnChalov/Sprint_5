from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    PERSONAL_ACCOUNT_BUTTON,
    LOGIN_EMAIL_INPUT,
    LOGIN_PASSWORD_INPUT,
    LOGIN_BUTTON,
    LOGOUT_BUTTON,
    CONSTRUCTOR_BUTTON,
    LOGO
)


class TestAccount:

    def test_go_to_personal_account(self, driver, registered_user):
        email, password = registered_user

        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LOGOUT_BUTTON)
        )

        assert driver.find_element(*LOGOUT_BUTTON).is_displayed()

    def test_logout(self, driver, registered_user):
        email, password = registered_user

        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LOGOUT_BUTTON)
        )

        driver.find_element(*LOGOUT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        assert "/login" in driver.current_url

    def test_go_to_constructor_from_account(self, driver, registered_user):
        email, password = registered_user

        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LOGOUT_BUTTON)
        )

        driver.find_element(*CONSTRUCTOR_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )

        assert driver.current_url == "https://stellarburgers.education-services.ru/"

    def test_go_to_constructor_by_logo(self, driver, registered_user):
        email, password = registered_user

        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LOGOUT_BUTTON)
        )

        driver.find_element(*LOGO).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )

        assert driver.current_url == "https://stellarburgers.education-services.ru/"