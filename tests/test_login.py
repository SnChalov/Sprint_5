from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    PERSONAL_ACCOUNT_BUTTON,
    LOGIN_ACCOUNT_BUTTON,
    LOGIN_EMAIL_INPUT,
    LOGIN_PASSWORD_INPUT,
    LOGIN_BUTTON,
    AUTH_LOGIN_LINK
)


class TestLogin:

    def test_login_via_personal_account(self, driver, registered_user):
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

        assert driver.current_url == "https://stellarburgers.education-services.ru/"
        
    def test_login_via_login_account_button(self, driver, registered_user):
        email, password = registered_user

        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*LOGIN_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )

        assert driver.current_url == "https://stellarburgers.education-services.ru/"

    def test_login_via_registration_form(self, driver, registered_user):
        email, password = registered_user

        driver.get("https://stellarburgers.education-services.ru/register")

        driver.find_element(*AUTH_LOGIN_LINK).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )

        assert driver.current_url == "https://stellarburgers.education-services.ru/"

    def test_login_via_password_recovery(self, driver, registered_user):
        email, password = registered_user

        driver.get("https://stellarburgers.education-services.ru/forgot-password")

        driver.find_element(*AUTH_LOGIN_LINK).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )

        assert driver.current_url == "https://stellarburgers.education-services.ru/"