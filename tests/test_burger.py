from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from src.ingredient_types import INGREDIENT_TYPE_FILLING
from src.data import BurgerData


class TestBurger:

    def test_burger_bun_is_none(self):
        burger = Burger()
        assert burger.bun is None

    def test_burger_ingredients_list_is_empty(self):
        burger = Burger()
        assert burger.ingredients == []

    def test_burger_ingredients_list_type(self):
        burger = Burger()
        assert type(burger.ingredients) == list

    def test_set_buns(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient(self):
        burger = Burger()
        ingredient = Ingredient(
            INGREDIENT_TYPE_FILLING, BurgerData.filling[0], BurgerData.price[0]
        )
        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]

    def test_remove_ingredient(self, mock_ingredient_filling, mock_ingredient_sauce):
        burger = Burger()
        burger.add_ingredient(mock_ingredient_sauce)
        burger.add_ingredient(mock_ingredient_filling)
        burger.remove_ingredient(0)

        assert burger.ingredients == [mock_ingredient_filling]

    def test_move_ingredient(self, mock_ingredient_filling, mock_ingredient_sauce):
        burger = Burger()
        burger.add_ingredient(mock_ingredient_filling)
        burger.add_ingredient(mock_ingredient_sauce)
        burger.move_ingredient(0, 1)

        assert burger.ingredients == [mock_ingredient_sauce, mock_ingredient_filling]

    def test_get_price(self, mock_bun, mock_ingredient_filling, mock_ingredient_sauce):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_filling)
        burger.add_ingredient(mock_ingredient_sauce)

        assert burger.get_price() == 40

    def test_get_receipt(
        self, mock_bun, mock_ingredient_filling, mock_ingredient_sauce
    ):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient_filling)
        burger.add_ingredient(mock_ingredient_sauce)
        receipt = (
            f"(==== {mock_bun.get_name()} ====)\n"
            f"= {mock_ingredient_filling.get_type().lower()} {mock_ingredient_filling.get_name()} =\n"
            f"= {mock_ingredient_sauce.get_type().lower()} {mock_ingredient_sauce.get_name()} =\n"
            f"(==== {mock_bun.get_name()} ====)\n\n"
            f"Price: {burger.get_price()}"
        )

        assert burger.get_receipt() == receipt
