from itertools import chain


class Product:
    """Класс для представления продукта"""

    def __init__(self, name: str, description: str, initial_price: float, quantity: int) -> None:
        """Метод для инициализации экземпляра класса. Задаются значения атрибутам экземпляра"""
        self.name = name
        self.description = description
        if initial_price <= 0:
            raise ValueError("Цена не должна быть нулевая или отрицательная")
        self.price = initial_price
        self.quantity = quantity

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        if hasattr(self, "_Product__price"):
            if new_price <= 0:
                print("Цена не должна быть нулевая или отрицательная")
                new_price = self.price
            elif new_price < self.price:
                to_decrease_price = input("Вы уверены, что хотите установить цену ниже текущей? Y/N").lower()
                while to_decrease_price not in ("y", "n"):
                    to_decrease_price = input("""Пожалуйста, вводите только 'Y' or 'N'\n
                        Вы уверены, что хотите установить цену ниже текущей? Y/N""").lower()
                if to_decrease_price == "n":
                    new_price = self.price
        self.__price = new_price

    @classmethod
    def new_product(cls, params: dict, products: list[list[Product]]) -> Product:
        for prod in chain.from_iterable(products):
            if prod.name == params["name"]:
                prod.quantity += params["quantity"]
                prod.price = max(params["price"], prod.price)
                return prod
        return cls(params["name"], params["description"], params["price"], params["quantity"])


class Category:
    """Класс для представления категорий продуктов"""

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list[Product]) -> None:
        """Метод для инициализации экземпляра класса. Задаются значения атрибутам экземпляра"""
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def add_product(self, prod: Product) -> None:
        """Добавляет продукт список продуктов категории"""
        self.__products.append(prod)
        type(self).product_count += 1

    @property
    def get_list_product(self) -> str:
        return "\n".join(f"{el.name}, {el.price} руб. Остаток: {el.quantity} шт." for el in self.__products)
