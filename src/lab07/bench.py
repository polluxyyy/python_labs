import random
from multiprocessing import Pool, TimeoutError
from pathlib import Path
from timeit import timeit

from src.lab04.io_txt_csv import write_csv
from src.lab07.search import binary_search, linear_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort


def measure(fn, *args):
    return timeit(lambda: fn(*args), number=1)


def limited_sort(fn, data):
    # Отдельный процесс позволяет остановить долгий запуск и на Windows.
    with Pool(1) as pool:
        job = pool.apply_async(measure, (fn, data))
        try:
            return job.get(timeout=5)
        except TimeoutError:
            return "тайм-аут 5 с"


def search_batch(fn, nums, queries):
    for x in queries:
        fn(nums, x)


def main():
    random.seed(42)
    rows = []
    print(f"{'task':<10} {'n':>7}  {'impl':<20} {'seconds':>14}")

    def record(task, n, impl, seconds):
        if isinstance(seconds, float):
            seconds = f"{seconds:.6f}"
        print(f"{task:<10} {n:>7}  {impl:<20} {seconds:>14}", flush=True)
        rows.append((task, n, impl, seconds))

    for n in (1000, 10000, 100000):
        data = [random.randrange(n) for _ in range(n)]
        for fn in (bubble_sort, insertion_sort, selection_sort, sorted):
            if n == 100000 and fn is not sorted:
                seconds = limited_sort(fn, data)
            else:
                seconds = measure(fn, data)
            record("sort", n, fn.__name__, seconds)

    n = 100000
    data = list(range(n))
    random.shuffle(data)
    queries = [random.randrange(n) for _ in range(10000)]
    record("search", n, "linear_search", measure(search_batch, linear_search, data, queries))
    record("search", n, "prepare_sorted", measure(sorted, data))
    ordered = sorted(data)
    record("search", n, "binary_search", measure(search_batch, binary_search, ordered, queries))

    for n in (1000, 10000):
        data = random.sample(range(1, 10 * n), n)
        # Только два отрицательных числа: их сумма точно есть и пара стоит в конце.
        data[-2:] = [-10 * n, -20 * n]
        target = -30 * n
        for fn in (two_sum_brute, two_sum_fast):
            record("two_sum", n, fn.__name__, measure(fn, data, target))

    path = Path("data/lab07/bench.csv")
    path.parent.mkdir(parents=True, exist_ok=True)
    write_csv(rows, path, header=("task", "n", "impl", "seconds"))


if __name__ == "__main__":
    main()
