import pytest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from generators import generate_email, generate_password
from locators import (
    NAME_INPUT,
    EMAIL_INPUT,
    PASSWORD_INPUT,
    REGISTER_BUTTON,
)

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.fixture
def registered_user(driver):
    password = generate_password()

    for _ in range(10):
        email = generate_email()

        driver.get(
            "https://stellarburgers.education-services.ru/register"
        )

        driver.find_element(*NAME_INPUT).send_keys("Test Testov")
        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys(password)

        driver.find_element(*REGISTER_BUTTON).click()

        try:
            WebDriverWait(driver, 5).until(
                EC.url_contains("/login")
            )
            return email, password

        except TimeoutException:
            continue

    raise AssertionError(
        "Не удалось зарегистрировать уникального пользователя "
        "за 10 попыток"
    )

@pytest.fixture
def register_user(driver):
    password = generate_password()

    for _ in range(10):
        email = generate_email()

        driver.get(
            "https://stellarburgers.education-services.ru/register"
        )

        driver.find_element(*NAME_INPUT).send_keys("Test Testov")
        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys(password)

        driver.find_element(*REGISTER_BUTTON).click()

        try:
            WebDriverWait(driver, 5).until(
                EC.url_contains("/login")
            )
            return email, password

        except TimeoutException:
            continue

    raise AssertionError(
        "Не удалось зарегистрировать уникального пользователя "
        "за 10 попыток"
    )
    