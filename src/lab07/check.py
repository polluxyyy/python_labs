import random

from src.lab07.search import binary_search, linear_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort


def random_list():
    return [random.randint(-100, 100) for _ in range(random.randint(0, 50))]


def check_sorting(fn, trials=100):
    cases = [[], [5], [2, -1, 2]] + [random_list() for _ in range(trials)]
    for nums in cases:
        original = nums.copy()
        result = fn(nums)
        assert result == sorted(original), (fn.__name__, original, result)
        assert nums == original and result is not nums, (fn.__name__, original, nums)


def check_search():
    cases = [[], [5], [2, -1, 2]] + [random_list() for _ in range(100)]
    for nums in cases:
        ordered = sorted(nums)
        targets = [101, random.randint(-100, 100)]
        if nums:
            targets.extend([ordered[0], ordered[-1], random.choice(nums)])
        for x in targets:
            try:
                first = nums.index(x)
            except ValueError:
                first = -1
            assert linear_search(nums, x) == first, (nums, x, first)
            index = binary_search(ordered, x)
            if first == -1:
                assert index == -1, (ordered, x, index)
            else:
                assert 0 <= index < len(ordered) and ordered[index] == x, (ordered, x, index)


def check_two_sum(trials=100):
    cases = [([], 0), ([3], 6), ([3, 3], 6), ([1, 4, 2, 3], 5)]
    for _ in range(trials):
        cases.append((random_list(), random.randint(-200, 200)))
    for nums, target in cases:
        brute = two_sum_brute(nums, target)
        fast = two_sum_fast(nums, target)
        exists = any(target - x in nums[i + 1:] for i, x in enumerate(nums))
        for pair in (brute, fast):
            assert (pair is not None) == exists, (nums, target, pair)
            if pair is not None:
                i, j = pair
                assert 0 <= i < j < len(nums) and nums[i] + nums[j] == target, (nums, target, pair)


if __name__ == "__main__":
    random.seed(42)
    trials = 100
    for fn in (bubble_sort, insertion_sort, selection_sort):
        check_sorting(fn, trials)
    check_search()
    check_two_sum(trials)
    # Считаем наборы входных данных: 3 сортировки, поиск и Two Sum.
    total = 3 * (trials + 3) + 103 + (trials + 4)
    print(f"OK: {total} проверок")
