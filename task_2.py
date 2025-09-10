from multiprocessing import Pool, cpu_count
import time


def factorize_number(n: int) -> list[int]:
    """Повертає список усіх дільників числа n"""
    return [i for i in range(1, n + 1) if n % i == 0]


def factorize_sync(*numbers: int) -> list[list[int]]:
    """Синхронна версія факторизації"""
    return [factorize_number(n) for n in numbers]


def factorize_parallel(*numbers: int) -> list[list[int]]:
    """Паралельна версія факторизації з використанням кількох ядер"""
    with Pool(processes=cpu_count()) as pool:
        return pool.map(factorize_number, numbers)


if __name__ == "__main__":
    nums = [128, 255, 99999, 10651060]

    print("=== Синхронна версія ===")
    start = time.time()
    res_sync = factorize_sync(*nums)
    end = time.time()
    print(f"Час виконання: {end - start:.4f} сек")
    for n, r in zip(nums, res_sync):
        print(n, "->", r)

    print("\n=== Паралельна версія ===")
    start = time.time()
    res_parallel = factorize_parallel(*nums)
    end = time.time()
    print(f"Час виконання: {end - start:.4f} сек")
    for n, r in zip(nums, res_parallel):
        print(n, "->", r)

    # Тест
    a, b, c, d = factorize_sync(128, 255, 99999, 10651060)

    assert a == [1, 2, 4, 8, 16, 32, 64, 128]
    assert b == [1, 3, 5, 15, 17, 51, 85, 255]
    assert c == [1, 3, 9, 41, 123, 271, 369, 813, 2439,
                 11111, 33333, 99999]
    assert d == [1, 2, 4, 5, 7, 10, 14, 20, 28, 35, 70,
                 140, 76079, 152158, 304316, 380395, 532553,
                 760790, 1065106, 1521580, 2130212, 2662765,
                 5325530, 10651060]

    print("\nТести пройдено успішно ✅")
