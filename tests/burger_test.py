from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


def make_ingredient(price):
    ingredient = Mock(spec=Ingredient)
    ingredient.get_price.return_value = price
    return ingredient


class TestBurger:

    def test_new_burger_has_no_bun(self, burger):
        assert burger.bun is None

    def test_new_burger_has_no_ingredients(self, burger):
        assert burger.ingredients == []

    def test_set_buns_sets_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun is mock_bun

    def test_add_ingredient_appends_ingredient(self, burger, mock_sauce):
        burger.add_ingredient(mock_sauce)
        assert burger.ingredients == [mock_sauce]

    def test_add_two_ingredients_keeps_order(self, burger, mock_sauce, mock_filling):
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        assert burger.ingredients == [mock_sauce, mock_filling]

    @pytest.mark.parametrize('index', [0, 1, -1])
    def test_remove_ingredient_by_index(self, burger, mock_sauce, mock_filling, index):
        ingredients = [mock_sauce, mock_filling]
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        removed = ingredients.pop(index)

        burger.remove_ingredient(index)

        assert burger.ingredients == ingredients and removed not in burger.ingredients

    def test_remove_ingredient_with_wrong_index_raises_error(self, burger, mock_sauce):
        burger.add_ingredient(mock_sauce)
        with pytest.raises(IndexError):
            burger.remove_ingredient(5)

    @pytest.mark.parametrize('index, new_index, expected_order', [
        (0, 2, ['b', 'c', 'a']),
        (2, 0, ['c', 'a', 'b']),
        (1, 0, ['b', 'a', 'c']),
        (1, 1, ['a', 'b', 'c']),
    ])
    def test_move_ingredient_changes_position(self, burger, index, new_index, expected_order):
        named = {}
        for name in ['a', 'b', 'c']:
            named[name] = Mock(spec=Ingredient)
            burger.add_ingredient(named[name])

        burger.move_ingredient(index, new_index)

        assert burger.ingredients == [named[name] for name in expected_order]

    @pytest.mark.parametrize('bun_price, ingredient_prices, expected_price', [
        (100, [], 200),
        (100, [50], 250),
        (200, [100, 300], 800),
        (0, [10.5, 20.25], 30.75),
        (988.5, [90, 3000, 15], 5082),
    ])
    def test_get_price_counts_two_buns_and_all_ingredients(
            self, burger, bun_price, ingredient_prices, expected_price):
        bun = Mock(spec=Bun)
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)
        for price in ingredient_prices:
            burger.add_ingredient(make_ingredient(price))

        assert burger.get_price() == expected_price

    def test_get_price_calls_bun_get_price(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        burger.get_price()
        mock_bun.get_price.assert_called_once()

    def test_get_receipt_without_ingredients(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        expected = '(==== black bun ====)\n(==== black bun ====)\n\nPrice: 200'

        assert burger.get_receipt() == expected

    def test_get_receipt_with_ingredients(self, burger, mock_bun, mock_sauce, mock_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        expected = (
            '(==== black bun ====)\n'
            '= sauce hot sauce =\n'
            '= filling cutlet =\n'
            '(==== black bun ====)\n'
            '\n'
            'Price: 500'
        )

        assert burger.get_receipt() == expected
