from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from tests.pages.base_page import BasePage


class HomePage(BasePage):
    HERO_SLIDES = (By.CSS_SELECTOR, ".hero__slide")
    HERO_DOTS = (By.CSS_SELECTOR, ".hero__dot")
    NEW_ARRIVALS_GRID = (By.ID, "products-grid")
    CATEGORY_TILES = (By.CSS_SELECTOR, ".category-tile")

    def wait_for_home_loaded(self):
        self.wait.until(EC.presence_of_element_located(self.NEW_ARRIVALS_GRID))
        self.wait_for_products(min_count=1)

    def click_hero_dot(self, index: int = 1):
        dots = self.wait.until(EC.presence_of_all_elements_located(self.HERO_DOTS))
        dots[index].click()

    def active_hero_slides_count(self) -> int:
        return len(self.driver.find_elements(By.CSS_SELECTOR, ".hero__slide.active"))
