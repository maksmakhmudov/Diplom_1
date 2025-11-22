import pytest
import allure
from burger import Burger
from data_test import IngredientConstants as IC, Receipt
from utils import Utils


class TestBurger:
    @allure.title('Проверка начального состояния артибута булка в бургере')
    def test_bun_in_burger_state(self):
        burger = Burger()
        assert burger.bun is None

    @allure.title('Проверка начального состояния артибута ингрeдиенты в бургере')
    def test_ingredients_in_burger_state(self):
        burger = Burger()
        assert burger.ingredients == []

    @allure.title('Успешная установка определенной булки для бургера')
    def test_set_buns_for_burger(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    @allure.title('Успешное доваление соуса или начинки в бургер')
    @pytest.mark.parametrize('ingredient_data', [
        [IC.SAUCE_TYPE, IC.SAUCE_NAME, IC.SAUCE_PRICE],
        [IC.FILLING_TYPE, IC.FILLING_NAME, IC.FILLING_PRICE]
    ])
    def test_add_one_ingredient_in_burger(self, ingredient_data):
        burger = Burger()
        mock_ingredient = Utils.mock_ingredient(ingredient_data)
        burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient

    @allure.title('Успешное добаление двух одинаковых ингредиентов в бургер')
    def test_add_two_same_ingredients_in_burger(self):
        burger = Burger()
        mock_ingredient1 = Utils.mock_ingredient(IC.TWO_SAME_INGREDIENTS[0])
        mock_ingredient2 = Utils.mock_ingredient(IC.TWO_SAME_INGREDIENTS[1])
        
        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)
        
        assert len(burger.ingredients) == 2
        assert burger.ingredients == [mock_ingredient1, mock_ingredient2]

    @allure.title('Успешное добаление соуса и начинки в бургер')
    def test_add_sauce_and_filling_in_burger(self):
        burger = Burger()
        mock_sauce = Utils.mock_ingredient(IC.SAUCE_AND_FILLING[0])
        mock_filling = Utils.mock_ingredient(IC.SAUCE_AND_FILLING[1])
        
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        
        assert len(burger.ingredients) == 2
        assert burger.ingredients == [mock_sauce, mock_filling]

    @allure.title('Успешное добаление трех ингредиентов в бургер')
    def test_add_three_ingredients_in_burger(self):
        burger = Burger()
        mock_ingredients = []
        
        for ingredient_data in IC.THREE_INGREDIENTS:
            mock_ingredient = Utils.mock_ingredient(ingredient_data)
            burger.add_ingredient(mock_ingredient)
            mock_ingredients.append(mock_ingredient)
        
        assert len(burger.ingredients) == 3
        assert burger.ingredients == mock_ingredients

    @allure.title('Успешное удаление первого ингредиента из трех')
    def test_remove_first_ingredient_from_three(self):
        burger = Burger()
        mock_ingredients = []
        
        for ingredient_data in IC.THREE_INGREDIENTS:
            mock_ingredient = Utils.mock_ingredient(ingredient_data)
            burger.add_ingredient(mock_ingredient)
            mock_ingredients.append(mock_ingredient)
        
        removed_ingredient = mock_ingredients[0]
        burger.remove_ingredient(0)
        
        assert len(burger.ingredients) == 2
        assert removed_ingredient not in burger.ingredients
        assert burger.ingredients == mock_ingredients[1:]

    @allure.title('Успешное удаление среднего ингредиента из трех')
    def test_remove_middle_ingredient_from_three(self):
        burger = Burger()
        mock_ingredients = []
        
        for ingredient_data in IC.THREE_INGREDIENTS:
            mock_ingredient = Utils.mock_ingredient(ingredient_data)
            burger.add_ingredient(mock_ingredient)
            mock_ingredients.append(mock_ingredient)
        
        removed_ingredient = mock_ingredients[1]
        burger.remove_ingredient(1)
        
        assert len(burger.ingredients) == 2
        assert removed_ingredient not in burger.ingredients
        assert burger.ingredients == [mock_ingredients[0], mock_ingredients[2]]

    @allure.title('Успешное удаление последнего ингредиента из трех')
    def test_remove_last_ingredient_from_three(self):
        burger = Burger()
        mock_ingredients = []
        
        for ingredient_data in IC.THREE_INGREDIENTS:
            mock_ingredient = Utils.mock_ingredient(ingredient_data)
            burger.add_ingredient(mock_ingredient)
            mock_ingredients.append(mock_ingredient)
        
        removed_ingredient = mock_ingredients[2]
        burger.remove_ingredient(2)
        
        assert len(burger.ingredients) == 2
        assert removed_ingredient not in burger.ingredients
        assert burger.ingredients == mock_ingredients[:2]

    @allure.title('Успешное удаление первого ингредиента из двух')
    def test_remove_first_ingredient_from_two(self, mock_sauce, mock_filling):
        burger = Burger()
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_filling

    @allure.title('Успешное удаление последнего ингредиента')
    def test_remove_last_ingredient(self, mock_sauce, mock_filling):
        burger = Burger()
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        burger.remove_ingredient(0)  # Удаляем первый, чтобы остался один
        
        burger.remove_ingredient(0)  # Удаляем последний
        assert len(burger.ingredients) == 0
        assert burger.ingredients == []

    @allure.title('Успешное перемещение ингредиента в бургере')
    def test_move_one_ingredient_in_burger(self, mock_sauce, mock_filling):
        burger = Burger()
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        
        # Исходный порядок: [sauce, filling]
        burger.move_ingredient(1, 0)  # Перемещаем filling на позицию 0
        
        # Ожидаемый порядок: [filling, sauce]
        assert burger.ingredients == [mock_filling, mock_sauce]

    @allure.title('Успешное перемещение ингредиента с первой на последнюю позицию')
    def test_move_ingredient_first_to_last(self):
        burger = Burger()
        mock_ingredients = []
        
        for ingredient_data in IC.THREE_INGREDIENTS:
            mock_ingredient = Utils.mock_ingredient(ingredient_data)
            burger.add_ingredient(mock_ingredient)
            mock_ingredients.append(mock_ingredient)
        
        # Исходный порядок: [0, 1, 2]
        burger.move_ingredient(0, 2)  # Перемещаем первый на последнюю позицию
        
        # Ожидаемый порядок: [1, 2, 0]
        assert burger.ingredients == [mock_ingredients[1], mock_ingredients[2], mock_ingredients[0]]

    @allure.title('Успешное перемещение ингредиента с последней на первую позицию')
    def test_move_ingredient_last_to_first(self):
        burger = Burger()
        mock_ingredients = []
        
        for ingredient_data in IC.THREE_INGREDIENTS:
            mock_ingredient = Utils.mock_ingredient(ingredient_data)
            burger.add_ingredient(mock_ingredient)
            mock_ingredients.append(mock_ingredient)
        
        # Исходный порядок: [0, 1, 2]
        burger.move_ingredient(2, 0)  # Перемещаем последний на первую позицию
        
        # Ожидаемый порядок: [2, 0, 1]
        assert burger.ingredients == [mock_ingredients[2], mock_ingredients[0], mock_ingredients[1]]

    @allure.title('Успешное получение цены бургера с двумя одинаковыми ингредиентами')
    def test_get_price_burger_with_two_same_ingredients(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        
        for ingredient_data in IC.TWO_SAME_INGREDIENTS:
            mock_ingredient = Utils.mock_ingredient(ingredient_data)
            burger.add_ingredient(mock_ingredient)
        
        # Цена: булка (100 * 2) + 2 ингредиента (100 + 100) = 400
        assert burger.get_price() == 400

    @allure.title('Успешное получение цены бургера с соусом и начинкой')
    def test_get_price_burger_with_sauce_and_filling(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        
        for ingredient_data in IC.SAUCE_AND_FILLING:
            mock_ingredient = Utils.mock_ingredient(ingredient_data)
            burger.add_ingredient(mock_ingredient)
        
        # Цена: булка (100 * 2) + соус (100) + начинка (100) = 400
        assert burger.get_price() == 400

    @allure.title('Успешное получение цены бургера с тремя ингредиентами')
    def test_get_price_burger_with_three_ingredients(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        
        for ingredient_data in IC.THREE_INGREDIENTS:
            mock_ingredient = Utils.mock_ingredient(ingredient_data)
            burger.add_ingredient(mock_ingredient)
        
        # Цена: булка (100 * 2) + три ингредиента (100 + 200 + 100) = 600
        assert burger.get_price() == 600

    @allure.title('Успешный чек с названием булки, ингредиентов и итоговой суммы')
    def test_get_receipt_for_burger(self, mock_bun, mock_sauce, mock_filling):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_filling)
        burger.add_ingredient(mock_sauce)
        
        assert burger.get_receipt() == Receipt.BURGER_RECEIPT