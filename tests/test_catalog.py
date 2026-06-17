"""Category listing pages."""

import pytest
from selenium.webdriver.common.by import By

from tests.pages.catalog_page import CatalogPage


@pytest.mark.catalog
@pytest.mark.parametrize(
    "path,title_fragment,min_products",
    [
        ("/fabric.html", "Fabric", 1),
        ("/ready-to-wear.html", "Pret", 1),
        ("/new-in.html", "New In", 1),
        ("/sale.html", "Sale", 1),
    ],
)
def test_catalog_pages_render_products(driver, base_url, path, title_fragment, min_products):
    page = CatalogPage(driver, base_url)
    page.open(path)
    assert title_fragment in driver.title
    page.wait_for_products(min_count=min_products)
    assert len(driver.find_elements(*CatalogPage.PRODUCT_CARDS)) >= min_products


@pytest.mark.catalog
def test_instakhaadi_masonry_grid(driver, base_url):
    page = CatalogPage(driver, base_url)
    page.open("/instakhaadi.html")
    page.wait.until(
        lambda d: len(d.find_elements(By.CSS_SELECTOR, "#instakhaadi-grid .product-card")) >= 1
    )

    cards = driver.find_elements(By.CSS_SELECTOR, "#instakhaadi-grid .product-card")
    assert len(cards) >= 1
