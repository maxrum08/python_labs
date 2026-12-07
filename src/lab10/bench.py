import timeit
from collections import deque
from src.lab10.linked_list import ll_from_list, ll_prepend
from src.lib.io_txt_csv import write_csv


def bench_queue(n):
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_deque


def bench_linked_list(n):
    lst = list(range(n))
    ll = ll_from_list(lst)
    t_list = timeit.timeit(lambda: lst.insert(0, 5), number=n)
    t_ll = timeit.timeit(lambda: ll_prepend(ll, 5), number=n)
    return t_list, t_ll


def main():
    rows = []
    for n in (10_000, 100_000):
        t_list, t_deque = bench_queue(n)
        rows.append(("pop(0) / popleft", n, t_list, t_deque, t_list / t_deque))

        t_list, t_ll = bench_linked_list(n)
        rows.append(("insert(0) / ll_prepend", n, t_list, t_ll, t_list / t_ll))

    print(f"{'операция':<23} | {'n':<8} | {'list':<10} | {'deque/ll':<10} | {'во сколько раз':<13}")
    print("-" * 78)
    for operation, n, t_list, t_other, ratio in rows:
        print(f"{operation:<23} | {n:<8} | {t_list:<10.6f} | {t_other:<10.6f} | {ratio:<13.2f}")

    write_csv(rows, "data/lab10/bench.csv", header=("операция", "n", "list", "deque/ll", "во сколько раз"))


if __name__ == "__main__":
    main()