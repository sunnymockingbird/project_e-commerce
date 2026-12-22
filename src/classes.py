class Product:
    """Класс для представления продукта"""

    name: str
    description: str
    price: float
    quantity: int

    def __init__(self, name, description, price, quantity):
        """Метод для инициализации экземпляра класса. Задаются значения атрибутам экземпляра"""
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    """Класс для представления категорий продуктов"""

    name: str
    description: str
    products: list
    categories_counter = 0
    products_counter = 0

    def __init__(self, name, description, products):
        """Метод для инициализации экземпляра класса. Задаются значения атрибутам экземпляра"""
        self.name = name
        self.description = description
        self.products = products

        Category.categories_counter += 1
        Category.products_counter += len(products)
