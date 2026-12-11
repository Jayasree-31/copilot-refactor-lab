import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
        (["pear", "apple", "banana"], ["apple", "banana", "pear"]),
    ],
)
def test_bubble_sort(values, expected):
    result = bubble_sort(values)

    assert result is values
    assert values == expected


def test_bubble_sort_sorts_mutable_sequence_in_place():
    values = [5, 2, 8, 1]

    result = bubble_sort(values)

    assert result == [1, 2, 5, 8]
    assert values == [1, 2, 5, 8]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-2, 3], 13),
        ((value for value in [1, 2, 3]), 14),
        ([1.5, 2.5], 8.5),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == pytest.approx(expected)
