import builtins
from unittest.mock import patch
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


def test_init_product_invalid() -> None:
    with pytest.raises(ValueError, match="Цена не должна быть нулевая или отрицательная"):
        Product("Apple", "Fruit", 0, 10)


@pytest.mark.parametrize(
    "try_price, expected_result, answer",
    [
        (170, 170, None),
        (0, 150, None),
        (140, 140, "y"),
        (140, 150, "n")
    ]
)
def test_set_price(product_orange, try_price, expected_result, answer, capsys) -> None:
    with patch("builtins.input", return_value=answer) as mock_input:
        product_orange.price = try_price
        if answer is None:
            mock_input.assert_not_called()
        else:
            mock_input.assert_called_once()
    assert product_orange.price == expected_result
    captured = capsys.readouterr()
    if try_price == 0:
        assert captured.out.strip() == "Цена не должна быть нулевая или отрицательная"
    else:
        assert captured.out == ""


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
    assert category_fruits.category_count == 1
    assert category_fruits.product_count == 1


def test_get_list_product(category_fruits, product_orange) -> None:
    assert category_fruits.get_list_product == f"orange, 150 руб. Остаток: 10 шт."


@pytest.fixture
def product_tangerine() -> Product:
    return Product("tangerine", "citrus fruit", 250, 80)


def test_add_product(category_fruits, product_orange, product_tangerine) -> None:
    category_fruits.add_product(product_tangerine)
    assert category_fruits.category_count == 1
    assert category_fruits.product_count == 2

    resulting_products = "\n".join(
        f"{el.name}, {el.price} руб. Остаток: {el.quantity} шт." for el in (product_orange, product_tangerine)
    )
    assert category_fruits.get_list_product == resulting_products


@pytest.fixture
def products(product_orange, product_tangerine) -> list[list[Product]]:
    return [[product_orange], [product_tangerine]]


def test_new_product_existing(products, product_orange) -> None:
    params = {
        "name": "orange",
        "description": "citrus fruit",
        "price": 120,
        "quantity": 5
    }
    result = Product.new_product(params, products)
    assert result is product_orange
    assert result.quantity == 15
    assert result.price == 150


def test_new_product_new_item(products) -> None:
    params = {
        "name": "apple",
        "description": "fruit",
        "price": 100,
        "quantity": 20
    }

    result = Product.new_product(params, products)

    assert isinstance(result, Product)
    assert result.name == "apple"
    assert result.description == "fruit"
    assert result.price == 100
    assert result.quantity == 20