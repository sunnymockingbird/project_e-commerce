from unittest.mock import patch

import pytest

from src.classes import Category, Product
from src.data_loader import get_items


@pytest.fixture(autouse=True)
def reset_counters() -> None:
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def sample_of_file() -> list[dict]:
    info_data = [
        {
            "name": "TV",
            "description": "TV for fun",
            "products": [
                {"name": "Samsung1", "description": "one", "price": 10, "quantity": 1},
                {"name": "Samsung2", "description": "two", "price": 20, "quantity": 2},
            ],
        }
    ]
    return info_data


def test_get_items(sample_of_file) -> None:
    with patch("src.data_loader.read_file", return_value=sample_of_file):
        result = get_items("any_path.json")
        assert len(result) == 1
        assert isinstance(result[0], Category)

        assert result[0].name == "TV"
        assert result[0].description == "TV for fun"
        assert len(result[0].products) == 2

        assert isinstance(result[0].products[0], Product)
        assert result[0].products[0].name == "Samsung1"
        assert result[0].products[0].price == 10

        assert result[0].products[1].name == "Samsung2"
        assert result[0].products[1].quantity == 2

        assert Category.category_count == 1
        assert Category.product_count == 2


def test_get_items_empty() -> None:
    with patch("src.data_loader.read_file", return_value=[]):
        result = get_items("any_path.json")

    assert result == []
