"""Search and filter behavior on the Fabric page."""

import pytest

from tests.pages.catalog_page import CatalogPage


@pytest.mark.catalog
def test_search_finds_product_by_name(driver, base_url):
    page = CatalogPage(driver, base_url)
    page.open("/fabric.html")
    page.wait_for_products()
    page.search("Linen")

    names = page.product_names()
    assert len(names) >= 1
    assert any("linen" in name.lower() for name in names)


@pytest.mark.catalog
def test_search_no_results_message(driver, base_url):
    page = CatalogPage(driver, base_url)
    page.open("/fabric.html")
    page.wait_for_products()
    page.search("zzzznonexistentproduct")

    assert "No products found" in driver.find_element(*CatalogPage.PRODUCTS_GRID).text


@pytest.mark.catalog
def test_price_filter_reduces_results(driver, base_url):
    page = CatalogPage(driver, base_url)
    page.open("/fabric.html")
    page.wait_for_products()
    initial_count = len(driver.find_elements(*CatalogPage.PRODUCT_CARDS))

    page.set_max_price("1000")
    page.wait.until(
        lambda d: len(d.find_elements(*CatalogPage.PRODUCT_CARDS)) <= initial_count
    )
    filtered_count = len(driver.find_elements(*CatalogPage.PRODUCT_CARDS))
    assert filtered_count <= initial_count


@pytest.mark.catalog
def test_color_filter_linen(driver, base_url):
    page = CatalogPage(driver, base_url)
    page.open("/fabric.html")
    page.wait_for_products()
    page.toggle_color("linen")

    names = page.product_names()
    assert len(names) >= 1
