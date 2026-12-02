
import math

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoAlertPresentException
from pages.base_page import BasePage


class ProductPage(BasePage):

    def should_be_add_to_basket_button(self):
        assert self.is_element_present(
            (By.CSS_SELECTOR, "button.btn-add-to-basket")
        ), "Add to basket button is not presented"

    def add_product_to_basket(self):
        button = self.browser.find_element(
            By.CSS_SELECTOR, "button.btn-add-to-basket"
        )
        button.click()

    def solve_quiz_and_get_code(self):
        alert = self.browser.switch_to.alert
        x = alert.text.split(" ")[2]

        answer = str(math.log(abs(12 * math.sin(float(x)))))
        alert.send_keys(answer)
        alert.accept()

        try:
            alert = self.browser.switch_to.alert
            alert_text = alert.text
            print(f"Your code: {alert_text}")
            alert.accept()
        except NoAlertPresentException:
            print("No second alert presented")

    def get_product_name(self):
        return self.browser.find_element(
            By.CSS_SELECTOR, "h1"
        ).text

    def get_product_price(self):
        return self.browser.find_element(
            By.CSS_SELECTOR, ".price_color"
        ).text

    def should_be_success_message(self):
        assert self.is_element_present(
            (By.CSS_SELECTOR, ".alert-success")
        ), "Success message is not presented"

    def should_be_product_name(self, product_name):
        message = self.browser.find_element(
            By.CSS_SELECTOR, ".alert-success"
        ).text

        assert product_name in message, (
            "Product name is not presented in success message"
        )

    def should_be_basket_total(self, product_price):
        basket_total = self.browser.find_element(
            By.CSS_SELECTOR, ".basket-mini .price_color"
        ).text

        assert product_price == basket_total, (
            "Basket total does not match product price"
        )
