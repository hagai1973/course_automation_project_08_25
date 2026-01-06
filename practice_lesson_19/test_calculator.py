import pytest
from calculator import Calculator as Calc


@pytest.mark.smoke
def test_add_calc():
    calc = Calc()
    assert calc.add(10, 5) == 15


@pytest.mark.sanity
@pytest.mark.parametrize("num1, num2, expected", [
    (1, 2, 2),
    (-1, 1, -1),
    (0, 0, 0),
    (20, 5, 100),
    (-5, -5, 25)
])
def test_multiply_calc(num1, num2, expected):
    calc = Calc()
    # Boolean assertion: Pass / Fail
    assert calc.multiply(num1, num2) == expected


@pytest.mark.regression
@pytest.mark.parametrize("num1, num2, expected", [
    (1, 2, -1),
    (-1, 1, -2),
    (0, 0, 0),
    (20, 5, 15),
    (-5, -5, 0)
])
def test_subtract_calc(num1, num2, expected):
    calc = Calc()
    assert calc.subtract(10, 5) == 5


@pytest.mark.sanity
@pytest.mark.parametrize("num1, num2, expected", [(10, 2, 5,), (9, 3, 3), (8, 0, None)])
def test_divide_calc(num1, num2, expected):
    calc = Calc()
    assert calc.divide(num1, num2) == expected

def test_multiply_calc_exep():
    calc = Calc()
    with pytest.raises(TypeError):
        calc.multiply("a", 5, "")

if __name__ == "__main__":
    pytest.main()
