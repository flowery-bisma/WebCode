from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from tests.pages.base_page import BasePage


class CatalogPage(BasePage):
    SEARCH_INPUT = (By.ID, "search-input")
    SEARCH_BTN = (By.ID, "search-btn")
    PRODUCTS_GRID = (By.ID, "products-grid")
    PRICE_RANGE = (By.ID, "price-range")
    COLOR_CHECKBOX = (By.CSS_SELECTOR, ".filter__checkbox")
    SIZE_BUTTONS = (By.CSS_SELECTOR, ".filter__size-btn")

    def search(self, query: str):
        search_input = self.wait.until(EC.presence_of_element_located(self.SEARCH_INPUT))
        search_input.clear()
        search_input.send_keys(query)
        self.driver.find_element(*self.SEARCH_BTN).click()
        self.wait.until(
            lambda d: len(d.find_elements(*self.PRODUCT_CARDS)) >= 0
        )

    def set_max_price(self, value: str):
        slider = self.wait.until(EC.presence_of_element_located(self.PRICE_RANGE))
        self.driver.execute_script(
            "arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input'));",
            slider,
            value,
        )

    def toggle_color(self, color_value: str):
        checkbox = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, f".filter__checkbox[value='{color_value}']")
            )
        )
        if not checkbox.is_selected():
            checkbox.click()

    def select_size(self, size: str):
        btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, f".filter__size-btn[data-size='{size}']")
            )
        )
        btn.click()

    def product_names(self) -> list[str]:
        return [
            el.text.strip()
            for el in self.driver.find_elements(By.CSS_SELECTOR, ".product-card__name")
        ]
