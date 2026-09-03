from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from generators import generate_email, generate_password
from locators import (
    NAME_INPUT,
    EMAIL_INPUT,
    PASSWORD_INPUT,
    REGISTER_BUTTON,
    INVALID_PASSWORD_MESSAGE,
)


class TestRegistration:

    def test_successful_registration(self, driver, register_user):
        register_user

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        assert driver.current_url == (
            "https://stellarburgers.education-services.ru/login"
        )


    def test_registration_with_invalid_password(self, driver):
        driver.get("https://stellarburgers.education-services.ru/register")

        driver.find_element(*NAME_INPUT).send_keys("Test Testov")
        driver.find_element(*EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*PASSWORD_INPUT).send_keys("12345")

        driver.find_element(*REGISTER_BUTTON).click()

        error_message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(INVALID_PASSWORD_MESSAGE)
        )

        assert error_message.text == "Некорректный пароль"