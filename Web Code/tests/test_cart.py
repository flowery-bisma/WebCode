"""Shopping cart flows (localStorage-backed)."""

import pytest
from selenium.webdriver.common.by import By

from tests.pages.cart_page import CartPage
from tests.pages.home_page import HomePage


@pytest.mark.cart
def test_empty_cart_message(driver, base_url, empty_cart):
    cart = CartPage(driver, base_url)
    cart.open()
    assert cart.is_empty()
    assert "empty" in driver.find_element(*CartPage.EMPTY_MESSAGE).text.lower()


@pytest.mark.cart
def test_add_to_bag_from_home_updates_count(driver, base_url, empty_cart):
    home = HomePage(driver, base_url)
    home.open("/index.html")
    home.wait_for_home_loaded()

    add_btn = driver.find_elements(*HomePage.ADD_TO_BAG_BUTTONS)[0]
    home.safe_click(add_btn)

    home.wait.until(lambda d: home.get_cart_count_text() == "1")
    assert home.get_cart_count_text() == "1"


@pytest.mark.cart
def test_add_to_bag_shows_feedback(driver, base_url, empty_cart):
    home = HomePage(driver, base_url)
    home.open("/index.html")
    home.wait_for_home_loaded()

    add_btn = driver.find_elements(*HomePage.ADD_TO_BAG_BUTTONS)[0]
    home.safe_click(add_btn)

    add_btn = driver.find_elements(*HomePage.ADD_TO_BAG_BUTTONS)[0]
    home.wait.until(lambda d: "added" in add_btn.text.lower())


@pytest.mark.cart
def test_cart_page_lists_added_item(driver, base_url, empty_cart):
    home = HomePage(driver, base_url)
    home.open("/index.html")
    home.wait_for_home_loaded()

    product_name = driver.find_element(
        By.CSS_SELECTOR, ".product-card__name"
    ).get_attribute("textContent")
    home.safe_click(driver.find_elements(*HomePage.ADD_TO_BAG_BUTTONS)[0])
    home.go_to_cart_via_icon()

    cart = CartPage(driver, base_url)
    assert cart.item_count() == 1
    assert product_name in driver.page_source


@pytest.mark.cart
def test_remove_item_clears_cart(driver, base_url, empty_cart):
    home = HomePage(driver, base_url)
    home.open("/index.html")
    home.wait_for_home_loaded()
    home.safe_click(driver.find_elements(*HomePage.ADD_TO_BAG_BUTTONS)[0])
    home.go_to_cart_via_icon()

    cart = CartPage(driver, base_url)
    cart.remove_first_item()
    cart.wait.until(lambda d: cart.is_empty())
    assert cart.is_empty()


@pytest.mark.cart
def test_cart_icon_navigates_to_cart_page(driver, base_url, empty_cart):
    home = HomePage(driver, base_url)
    home.open("/index.html")
    home.go_to_cart_via_icon()
    assert "cart.html" in driver.current_url
    title = driver.find_element(*CartPage.CART_TITLE).get_attribute("textContent")
    assert "shopping bag" in title.strip().lower()
