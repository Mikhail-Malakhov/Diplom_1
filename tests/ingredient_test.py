import pytest

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestIngredient:

    @pytest.mark.parametrize('ingredient_type', [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING])
    def test_get_type_returns_type(self, ingredient_type):
        assert Ingredient(ingredient_type, 'cutlet', 100).get_type() == ingredient_type

    @pytest.mark.parametrize('name', ['hot sauce', 'dinosaur'])
    def test_get_name_returns_name(self, name):
        assert Ingredient(INGREDIENT_TYPE_SAUCE, name, 100).get_name() == name

    @pytest.mark.parametrize('price', [0, 200, 15.5])
    def test_get_price_returns_price(self, price):
        assert Ingredient(INGREDIENT_TYPE_FILLING, 'sausage', price).get_price() == price
