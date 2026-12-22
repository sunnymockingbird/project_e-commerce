import pytest

from src.classes import Category, Product


@pytest.fixture
def product_orange() -> Product:
    return Product("orange", "citrus fruit", 150, 10)


def test_init_product(product_orange) -> None:
    assert product_orange.name == "orange"
    assert product_orange.description == "citrus fruit"
    assert product_orange.price == 150.00
    assert product_orange.quantity == 10


@pytest.fixture(autouse=True)
def reset_counters() -> None:
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def category_fruits(product_orange) -> Category:
    return Category("fruits", "food: fruits", [product_orange])


def test_init_category(category_fruits, product_orange) -> None:
    assert category_fruits.name == "fruits"
    assert category_fruits.description == "food: fruits"
    assert category_fruits.products == [product_orange]
    assert category_fruits.category_count == 1
    assert category_fruits.product_count == 1
