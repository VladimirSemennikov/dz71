import pytest
from main import Calculator

class TestCalculator:
    @pytest.fixture
    def calculator(self):
        """Создает экземпляр калькулятора
        для использования в тестах"""
        return Calculator()

    def test_add(self, calculator):
        assert calculator.add(2, 5) == 7
        assert calculator.add(10, 5) == 15
        assert calculator.add(2, 50) == 52

    def test_substract(self, calculator):
        assert calculator.substract(5, 3) == 2
        assert calculator.substract(50, 3) == 47
        assert calculator.substract(15, 3) == 12

    def test_multy(self, calculator):
        assert calculator.multy(2,4) == 8
        assert calculator.multy(4,4) == 16
        assert calculator.multy(21, 4) == 84

    def test_divide(self, calculator):
        assert calculator.divide(8, 2) == 4
        assert calculator.divide(18, 2) == 9
        assert calculator.divide(80, 20) == 4
        with pytest.raises(ValueError, match="Нельзя делить на 0 !"):
            calculator.divide(1,0)