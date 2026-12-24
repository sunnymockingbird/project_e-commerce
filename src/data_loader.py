from pathlib import Path

from src.classes import Category, Product
from src.utils import read_file

BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "products.json"


def get_products(data: list[dict]) -> list[list[Product]]:
    products = []
    for el in data:
        one_type = []
        for item in el["products"]:
            product = Product(item["name"], item["description"], item["price"], item["quantity"])
            one_type.append(product)
        products.append(one_type)
    return products


def get_items(file_path: str | Path) -> tuple[list[Category], list[list[Product]]]:
    data = read_file(file_path)
    products = get_products(data)
    categories = []
    for el, prod in zip(data, products):
        category = Category(el["name"], el["description"], prod)
        categories.append(category)
    return categories, products
