"""Product detail page tests."""

import pytest
from selenium.webdriver.common.by import By

from tests.pages.product_detail_page import ProductDetailPage


@pytest.mark.catalog
def test_product_detail_loads_by_id(driver, base_url, empty_cart):
    page = ProductDetailPage(driver, base_url)
    page.open_product(1)

    name = driver.find_element(*ProductDetailPage.PRODUCT_NAME).get_attribute("textContent")
    assert "embroidered linen saree" in name.strip().lower()
    assert "PKR 3,500" in driver.find_element(*ProductDetailPage.PRODUCT_PRICE).text
    assert driver.find_element(*ProductDetailPage.PRODUCT_IMAGE).get_attribute("src")


@pytest.mark.catalog
def test_product_detail_size_selection(driver, base_url):
    page = ProductDetailPage(driver, base_url)
    page.open_product(1)
    page.select_size("M")


@pytest.mark.cart
def test_add_to_bag_from_product_detail(driver, base_url, empty_cart):
    page = ProductDetailPage(driver, base_url)
    page.open_product(1)
    page.add_to_bag()

    page.wait.until(lambda d: page.get_cart_count_text() == "1")
    assert page.get_cart_count_text() == "1"


@pytest.mark.catalog
def test_product_card_navigates_to_detail(driver, base_url):
    from tests.pages.home_page import HomePage

    home = HomePage(driver, base_url)
    home.open("/index.html")
    home.wait_for_home_loaded()

    name_el = driver.find_element(By.CSS_SELECTOR, ".product-card__name")
    home.safe_click(name_el)

    assert "product-detail.html" in driver.current_url
    assert "id=" in driver.current_url
