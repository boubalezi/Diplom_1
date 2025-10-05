import pytest
from unittest.mock import Mock
from src.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_price.return_value = 10
    bun.get_name.return_value = "Mock Bun"
    return bun


@pytest.fixture
def mock_ingredient_filling():
    ingredient = Mock()
    ingredient.get_price.return_value = 5
    ingredient.get_name.return_value = "Mock Filling"
    ingredient.get_type.return_value = INGREDIENT_TYPE_FILLING
    return ingredient


@pytest.fixture
def mock_ingredient_sauce():
    ingredient = Mock()
    ingredient.get_price.return_value = 15
    ingredient.get_name.return_value = "Mock Sauce"
    ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
    return ingredient
