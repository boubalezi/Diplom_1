from praktikum.bun import Bun
from src.data import BurgerData
import pytest


class TestBun:

    @pytest.mark.parametrize(
        "name, price",
        [
            (BurgerData.name[0], BurgerData.price[0]),
            (BurgerData.name[1], BurgerData.price[1]),
            (BurgerData.name[2], BurgerData.price[2]),
        ],
    )
    def test_get_bun_name_valid(self, name, price):
        bun = Bun(name, price)

        assert bun.get_name() == name

    @pytest.mark.parametrize(
        "name, price",
        [
            (BurgerData.name[0], BurgerData.price[0]),
            (BurgerData.name[1], BurgerData.price[1]),
            (BurgerData.name[2], BurgerData.price[2]),
        ],
    )
    def test_get_bun_price_valid(self, name, price):
        bun = Bun(name, price)

        assert bun.get_price() == price

    @pytest.mark.parametrize("name, price", BurgerData.invalid_buns_data)
    def test_get_bun_name_invalid(self, name, price):
        bun = Bun(name, price)

        assert bun.get_name() == name

    @pytest.mark.parametrize("name, price", BurgerData.invalid_buns_data)
    def test_get_bun_price_invalid(self, name, price):
        bun = Bun(name, price)

        assert bun.get_price() == price
