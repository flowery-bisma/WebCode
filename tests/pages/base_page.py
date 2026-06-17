from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    LOGO = (By.CSS_SELECTOR, ".header__logo, .header__logo a, a.header__logo")
    NAV_LINKS = (By.CSS_SELECTOR, ".header__nav-link")
    CART_ICON = (By.ID, "cart-icon")
    CART_COUNT = (By.ID, "cart-count")
    PRODUCT_CARDS = (By.CSS_SELECTOR, ".product-card")
    ADD_TO_BAG_BUTTONS = (By.CSS_SELECTOR, ".product-card .btn--primary")

    def __init__(self, driver, base_url: str):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, 10)

    def open(self, path: str = "/index.html"):
        if not path.startswith("/"):
            path = f"/{path}"
        self.driver.get(f"{self.base_url}{path}")

    def wait_for_products(self, min_count: int = 1):
        self.wait.until(
            lambda d: len(d.find_elements(*self.PRODUCT_CARDS)) >= min_count
        )

    def click_nav(self, link_text: str):
        link = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//nav[contains(@class,'header__nav')]//a[normalize-space()='{link_text}']")
            )
        )
        link.click()

    def go_to_cart_via_icon(self):
        icon = self.wait.until(EC.presence_of_element_located(self.CART_ICON))
        self.safe_click(icon)
        self.wait.until(EC.url_contains("cart.html"))

    def get_cart_count_text(self) -> str:
        el = self.driver.find_element(*self.CART_COUNT)
        return el.text.strip()

    def clear_cart_storage(self):
        self.driver.execute_script("window.localStorage.removeItem('cart');")

    def safe_click(self, element):
        """Scroll into view and click; fall back to JS click if intercepted."""
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
            element,
        )
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)
