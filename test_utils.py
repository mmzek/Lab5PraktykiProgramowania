import pytest
import utils
from unittest import TestCase


@pytest.mark.parametrize(
    "a, b, expected ", [(1, 2, 3), (2, 3, 5), (3, 4, 7), (4, 5, 9)]
)
def test_add(a, b, expected):
    result = utils.add(a, b)
    assert result == expected


@pytest.mark.parametrize(
    "a, b, expected ", [(1, 2, -1), (2, 3, -1), (3, 4, -1), (4, 5, -1)]
)
def test_subtract(a, b, expected):
    result = utils.subtract(a, b)
    assert result == expected


@pytest.mark.parametrize(
    "a, b, expected ", [(1, 2, 2), (2, 3, 6), (3, 4, 12), (4, 5, 20)]
)
def test_multiply(a, b, expected):
    result = utils.multiply(a, b)
    assert result == expected


@pytest.mark.parametrize("a, b, expected ", [(1, 2, 0.5), (3, 4, 0.75), (4, 5, 0.8)])
def test_divide(a, b, expected):
    result = utils.divide(a, b)
    assert result == expected


class DriverTestCase(TestCase):
    def test_convert_0(self):
        self.assertEqual(utils.natural_to_binary(0), "0")

    def test_convert_1(self):
        self.assertEqual(utils.natural_to_binary(1), "1")

    def test_convert_10(self):
        self.assertEqual(utils.natural_to_binary(10), "1010")

    def test_convert_100(self):
        self.assertEqual(utils.natural_to_binary(100), "1100100")

    def test_number_above_range(self):
        with self.assertRaises(ValueError):
            utils.natural_to_binary(101)

    def test_float_number(self):
        with self.assertRaises(TypeError):
            utils.natural_to_binary(2.5)
