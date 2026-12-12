import pytest

from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestDatabase:

    def test_available_buns_returns_three_buns(self):
        assert len(Database().available_buns()) == 3

    @pytest.mark.parametrize('index, name, price', [
        (0, 'black bun', 100),
        (1, 'white bun', 200),
        (2, 'red bun', 300),
    ])
    def test_available_buns_content(self, index, name, price):
        bun = Database().available_buns()[index]
        assert (bun.get_name(), bun.get_price()) == (name, price)

    def test_available_ingredients_returns_six_ingredients(self):
        assert len(Database().available_ingredients()) == 6

    @pytest.mark.parametrize('index, ingredient_type, name, price', [
        (0, INGREDIENT_TYPE_SAUCE, 'hot sauce', 100),
        (1, INGREDIENT_TYPE_SAUCE, 'sour cream', 200),
        (2, INGREDIENT_TYPE_SAUCE, 'chili sauce', 300),
        (3, INGREDIENT_TYPE_FILLING, 'cutlet', 100),
        (4, INGREDIENT_TYPE_FILLING, 'dinosaur', 200),
        (5, INGREDIENT_TYPE_FILLING, 'sausage', 300),
    ])
    def test_available_ingredients_content(self, index, ingredient_type, name, price):
        ingredient = Database().available_ingredients()[index]
        assert (ingredient.get_type(), ingredient.get_name(), ingredient.get_price()) == \
               (ingredient_type, name, price)
