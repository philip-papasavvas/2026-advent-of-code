import pytest

from day01 import bottom_n_product, parse_numbers, top_n_product


@pytest.fixture
def sample_nums() -> list[int]:
    return parse_numbers("2 2 2 2  3 3 3  5 5 5  7 7  11  13")


def test_parse_numbers():
    assert parse_numbers("10\n20  30\n") == [10, 20, 30]


def test_top_n_product(sample_nums):
    assert top_n_product(sample_nums, n=3) == 2 * 3 * 5


def test_bottom_n_product(sample_nums):
    assert bottom_n_product(sample_nums, n=3) == 7 * 11 * 13
