from praktikum.ingredient import Ingredient
from src.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
from src.data import BurgerData
import pytest


class TestIngredient:

    @pytest.mark.parametrize(
        "type, name, price",
        [
            (INGREDIENT_TYPE_FILLING, BurgerData.filling[1], BurgerData.price[1]),
            (INGREDIENT_TYPE_SAUCE, BurgerData.sauce[0], BurgerData.price[0]),
        ],
    )
    def test_get_ingredient_type(self, type, name, price):
        ingredient = Ingredient(type, name, price)

        assert ingredient.get_type() == type

    @pytest.mark.parametrize(
        "type, name, price",
        [
            (INGREDIENT_TYPE_FILLING, BurgerData.filling[1], BurgerData.price[1]),
            (INGREDIENT_TYPE_SAUCE, BurgerData.sauce[0], BurgerData.price[0]),
        ],
    )
    def test_get_ingredient_name(self, type, name, price):
        ingredient = Ingredient(type, name, price)

        assert ingredient.get_name() == name

    @pytest.mark.parametrize(
        "type, name, price",
        [
            (INGREDIENT_TYPE_FILLING, BurgerData.filling[1], BurgerData.price[1]),
            (INGREDIENT_TYPE_SAUCE, BurgerData.sauce[0], BurgerData.price[0]),
        ],
    )
    def test_get_ingredient_price(self, type, name, price):
        ingredient = Ingredient(type, name, price)

        assert ingredient.get_price() == price
