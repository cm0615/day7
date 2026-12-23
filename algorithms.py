"""pytest 연습용 간단한 알고리즘 모음."""


def binary_search(numbers, target):
    """오름차순으로 정렬된 리스트에서 target의 인덱스를 반환한다. 없으면 -1."""
    left, right = 0, len(numbers) - 1

    while left <= right:
        mid = (left + right) // 2
        if numbers[mid] == target:
            return mid
        if numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def bubble_sort(numbers):
    """오름차순으로 정렬된 새 리스트를 반환한다. 원본은 바꾸지 않는다."""
    result = list(numbers)

    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:  # 교환이 없었다면 이미 정렬된 상태
            break

    return result


def factorial(n):
    """n!을 반환한다. 음수면 ValueError를 발생시킨다."""
    if n < 0:
        raise ValueError("n은 0 이상이어야 합니다")

    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
