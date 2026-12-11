"""Small array and number utility functions."""


def bubble_sort(arr):
    """Sort a mutable sequence in ascending 1order in place."""
    n = len(arr)

    for end in range(n - 1, 0, -1):
        swapped = False

        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True

        if not swapped:
            break

    return arr


def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers."""
    return sum(number * number for number in numbers)