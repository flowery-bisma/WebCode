from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from tests.pages.base_page import BasePage


class ProductDetailPage(BasePage):
    PRODUCT_NAME = (By.ID, "product-name")
    PRODUCT_PRICE = (By.ID, "product-price")
    PRODUCT_IMAGE = (By.ID, "product-image")
    ADD_TO_CART = (By.ID, "add-to-cart-btn")
    SIZE_BUTTONS = (By.CSS_SELECTOR, ".product-detail__size-btn")

    def open_product(self, product_id: int):
        super().open(f"/product-detail.html?id={product_id}")
        self.wait.until(
            EC.text_to_be_present_in_element(self.PRODUCT_NAME, "")
        )
        self.wait.until(
            lambda d: d.find_element(*self.PRODUCT_NAME).text != "Product Name"
        )

    def add_to_bag(self):
        btn = self.wait.until(EC.presence_of_element_located(self.ADD_TO_CART))
        self.safe_click(btn)

    def select_size(self, size_label: str):
        btn = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//button[contains(@class,'product-detail__size-btn') and normalize-space()='{size_label}']",
                )
            )
        )
        btn.click()
        assert "active" in btn.get_attribute("class")
