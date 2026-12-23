import pytest

from algorithms import binary_search, bubble_sort, factorial


# fixture: 여러 테스트가 함께 쓰는 데이터를 준비한다
@pytest.fixture
def sorted_numbers():
    return [1, 3, 5, 7, 9]


# --- binary_search ---

# parametrize: 같은 테스트를 입력값만 바꿔 여러 번 실행한다
@pytest.mark.parametrize("target, expected", [(1, 0), (5, 2), (9, 4)])
def test_binary_search_found(sorted_numbers, target, expected):
    assert binary_search(sorted_numbers, target) == expected


@pytest.mark.parametrize("target", [0, 4, 10])
def test_binary_search_not_found(sorted_numbers, target):
    assert binary_search(sorted_numbers, target) == -1


def test_binary_search_empty_list():
    assert binary_search([], 1) == -1


# --- bubble_sort ---

@pytest.mark.parametrize(
    "numbers, expected",
    [
        ([3, 1, 2], [1, 2, 3]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([1, 2, 3], [1, 2, 3]),
        ([2, 1, 2, 1], [1, 1, 2, 2]),
        ([0, -5, 3], [-5, 0, 3]),
        ([1], [1]),
        ([], []),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_does_not_change_original():
    original = [3, 1, 2]
    bubble_sort(original)
    assert original == [3, 1, 2]


# --- factorial ---

@pytest.mark.parametrize("n, expected", [(0, 1), (1, 1), (5, 120)])
def test_factorial(n, expected):
    assert factorial(n) == expected


# raises: 예외가 발생해야 통과한다
def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-1)
