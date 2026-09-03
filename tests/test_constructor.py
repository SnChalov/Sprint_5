from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    BUNS_TAB,
    BUNS_TAB_ACTIVE,
    SAUCES_TAB,
    SAUCES_TAB_ACTIVE,
    FILLINGS_TAB,
    FILLINGS_TAB_ACTIVE,
)


BASE_URL = "https://stellarburgers.education-services.ru/"


class TestConstructor:

    def test_constructor_buns(self, driver):
        driver.get(BASE_URL)

        driver.find_element(*SAUCES_TAB).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(SAUCES_TAB_ACTIVE)
        )

        driver.find_element(*BUNS_TAB).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(BUNS_TAB_ACTIVE)
        )

        assert driver.find_element(*BUNS_TAB_ACTIVE).is_displayed()


    def test_constructor_sauces(self, driver):
        driver.get(BASE_URL)

        driver.find_element(*SAUCES_TAB).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(SAUCES_TAB_ACTIVE)
        )

        assert driver.find_element(*SAUCES_TAB_ACTIVE).is_displayed()


    def test_constructor_fillings(self, driver):
        driver.get(BASE_URL)

        driver.find_element(*FILLINGS_TAB).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(FILLINGS_TAB_ACTIVE)
        )

        assert driver.find_element(*FILLINGS_TAB_ACTIVE).is_displayed()