import pytest

from app.calculator import Calculator

class TestCalculator:
    def setup_method(self):
        self.calculator = Calculator

    def test_adding_success(self):
        assert self.calculator.adding(self, 2, 2) == 4

    def test_adding_unsuccess(self):
        assert self.calculator.adding(self, 1, 1) == 3

    def test_zero_division(self):
        with pytest.raises(ZeroDivisionError):
            self.calculator.division(self, 1, 0)

    def test_multiply_success(self):
        assert self.calculator.multiply(self, 2, 3) == 6

    def test_division_success(self):
        assert self.calculator.division(self, 8, 2) == 4

    def test_subtraction_success(self):
        assert self.calculator.subtraction(self, 2, 1) == 1

    def teardown(self):
        print('Выполнение метода Teardown')