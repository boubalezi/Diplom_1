from praktikum.database import Database
from src.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
import pytest


class TestDataBase:

    @pytest.mark.parametrize(
        "index, expected_name, expected_price",
        [
            (0, "black bun", 100),
            (1, "white bun", 200),
            (2, "red bun", 300),
        ],
    )
    def test_available_buns(self, index, expected_name, expected_price):
        database = Database()
        bun = database.available_buns()[index]
        assert (bun.name, bun.price) == (expected_name, expected_price)

    @pytest.mark.parametrize(
        "index, expected_type, expected_name, expected_price",
        [
            (0, INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
            (1, INGREDIENT_TYPE_SAUCE, "sour cream", 200),
            (2, INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
            (3, INGREDIENT_TYPE_FILLING, "cutlet", 100),
            (4, INGREDIENT_TYPE_FILLING, "dinosaur", 200),
            (5, INGREDIENT_TYPE_FILLING, "sausage", 300),
        ],
    )
    def test_available_ingredients(
        self, index, expected_type, expected_name, expected_price
    ):
        database = Database()
        ingredient = database.available_ingredients()[index]

        assert (ingredient.type, ingredient.name, ingredient.price) == (
            expected_type,
            expected_name,
            expected_price,
        )
