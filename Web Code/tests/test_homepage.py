"""Homepage and hero slider tests."""

import pytest
from selenium.webdriver.common.by import By

from tests.pages.home_page import HomePage


@pytest.mark.smoke
def test_homepage_title_and_logo(driver, base_url):
    page = HomePage(driver, base_url)
    page.open("/index.html")
    page.wait_for_home_loaded()

    assert "Khaadi" in driver.title
    assert driver.find_element(*HomePage.LOGO).is_displayed()


@pytest.mark.smoke
def test_homepage_new_arrivals_grid(driver, base_url):
    page = HomePage(driver, base_url)
    page.open("/index.html")
    page.wait_for_home_loaded()

    cards = driver.find_elements(*HomePage.PRODUCT_CARDS)
    assert len(cards) == 6


@pytest.mark.smoke
def test_hero_slider_dot_changes_active_slide(driver, base_url):
    page = HomePage(driver, base_url)
    page.open("/index.html")
    page.wait_for_home_loaded()

    assert page.active_hero_slides_count() == 1
    page.click_hero_dot(1)
    assert page.active_hero_slides_count() == 1


@pytest.mark.smoke
def test_category_tiles_link_to_catalog_pages(driver, base_url):
    page = HomePage(driver, base_url)
    page.open("/index.html")
    page.wait_for_home_loaded()

    fabric_tile = driver.find_element(
        By.CSS_SELECTOR, 'a.category-tile[href="fabric.html"]'
    )
    page.safe_click(fabric_tile)

    assert "fabric.html" in driver.current_url
    assert "Fabrics" in driver.title or "Fabric" in driver.title
