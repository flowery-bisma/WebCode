from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from tests.pages.base_page import BasePage


class CartPage(BasePage):
    CART_TITLE = (By.CSS_SELECTOR, ".cart__title")
    CART_ITEMS = (By.ID, "cart-items")
    EMPTY_MESSAGE = (By.CSS_SELECTOR, ".cart__empty-message")
    CART_ITEM = (By.CSS_SELECTOR, ".cart__item")
    REMOVE_BUTTON = (By.CSS_SELECTOR, ".cart__item-remove")
    CHECKOUT_BTN = (By.CSS_SELECTOR, ".cart__checkout-btn")
    ORDER_SUMMARY = (By.ID, "cart-summary")

    def open(self):
        super().open("/cart.html")
        self.wait.until(EC.presence_of_element_located(self.CART_ITEMS))

    def is_empty(self) -> bool:
        return len(self.driver.find_elements(*self.EMPTY_MESSAGE)) > 0

    def item_count(self) -> int:
        return len(self.driver.find_elements(*self.CART_ITEM))

    def remove_first_item(self):
        btn = self.wait.until(EC.presence_of_element_located(self.REMOVE_BUTTON))
        self.safe_click(btn)
        self.wait.until(lambda d: True)
