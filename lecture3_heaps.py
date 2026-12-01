import math
import random
import time

def heapify(a, heap_size, i, stats):

    while True:
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < heap_size:
            stats["comparisons"] += 1
            if a[left] > a[largest]:
                largest = left

        if right < heap_size:
            stats["comparisons"] += 1
            if a[right] > a[largest]:
                largest = right

        if largest == i:
            break

        a[i], a[largest] = a[largest], a[i]
        i = largest

def build_max_heap(a, stats):

    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i, stats)

def heap_sort(values):

    a = values[:]
    stats = {"comparisons": 0}
    n = len(a)

    build_max_heap(a, stats)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        heapify(a, end, 0, stats)

    return a, stats["comparisons"]

def merge_sort(values):
    if len(values) <= 1:
        return values[:]

    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(values):

    a = values[:]
    stack = [(0, len(a) - 1)]

    while stack:
        low, high = stack.pop()

        if low >= high:
            continue
        mid = (low + high) // 2
        trio = [a[low], a[mid], a[high]]
        trio.sort()
        pivot = trio[1]

        i = low
        j = high

        while i <= j:
            while a[i] < pivot:
                i += 1
            while a[j] > pivot:
                j -= 1

            if i <= j:
                a[i], a[j] = a[j], a[i]
                i += 1
                j -= 1
        left_part = (low, j)
        right_part = (i, high)

        left_size = j - low
        right_size = high - i

        if left_size > right_size:
            if low < j:
                stack.append(left_part)
            if i < high:
                stack.append(right_part)
        else:
            if i < high:
                stack.append(right_part)
            if low < j:
                stack.append(left_part)

    return a

def run_tests():
    print("\n[1] Correctness tests")

    test_cases = {
        "empty": [],
        "one element": [7],
        "duplicates": [4, 2, 4, 1, 2, 1],
        "sorted": [1, 2, 3, 4, 5, 6],
        "reversed": [6, 5, 4, 3, 2, 1],
        "negative numbers": [0, -5, 8, -2, 3],
    }

    for name, data in test_cases.items():
        result, comparisons = heap_sort(data)
        assert result == sorted(data), f"Heap Sort failed: {name}"
        print(f"  {name:16} PASS | comparisons = {comparisons}")

    print("All tests passed.")

def benchmark():
    print("\n[2] Performance benchmark")
    sizes = [1_000, 10_000, 100_000, 1_000_000]

    heap_times = []
    merge_times = []
    quick_times = []
    heap_comparisons = []
    n_log_n = []

    random.seed(10)

    print(
        f"{'n':>10} | {'Heap Sort':>12} | {'Merge Sort':>12} | "
        f"{'Quick Sort':>12} | {'Heap comparisons':>18}"
    )
    print("-" * 78)

    for n in sizes:
        data = [random.randint(0, n * 10) for _ in range(n)]

        start = time.perf_counter()
        heap_result, comparisons = heap_sort(data)
        heap_time = time.perf_counter() - start

        start = time.perf_counter()
        merge_result = merge_sort(data)
        merge_time = time.perf_counter() - start

        start = time.perf_counter()
        quick_result = quick_sort(data)
        quick_time = time.perf_counter() - start

        expected = sorted(data)
        assert heap_result == expected
        assert merge_result == expected
        assert quick_result == expected

        heap_times.append(heap_time)
        merge_times.append(merge_time)
        quick_times.append(quick_time)
        heap_comparisons.append(comparisons)
        n_log_n.append(n * math.log2(n))

        print(
            f"{n:10,} | {heap_time:11.4f}s | {merge_time:11.4f}s | "
            f"{quick_time:11.4f}s | {comparisons:18,}"
        )

    return sizes, heap_times, merge_times, quick_times, heap_comparisons, n_log_n

def show_plots(results):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nMatplotlib is not installed.")
        print("Install it using: pip install matplotlib")
        return

    sizes, heap_times, merge_times, quick_times, comparisons, n_log_n = results
    plt.figure(figsize=(9, 5))
    plt.plot(sizes, heap_times, marker="o", label="Heap Sort")
    plt.plot(sizes, merge_times, marker="o", label="Merge Sort")
    plt.plot(sizes, quick_times, marker="o", label="Quick Sort")
    plt.xlabel("Input size (n)")
    plt.ylabel("Running time (seconds)")
    plt.title("Heap Sort vs Merge Sort vs Quick Sort")
    plt.xscale("log")
    plt.yscale("log")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.figure(figsize=(9, 5))
    plt.plot(sizes, comparisons, marker="o", label="Heap Sort comparisons")
    plt.plot(sizes, n_log_n, marker="o", label="n * log2(n)")
    plt.xlabel("Input size (n)")
    plt.ylabel("Number of operations / reference")
    plt.title("Heap Sort Comparisons vs n log2(n)")
    plt.xscale("log")
    plt.yscale("log")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.show()

if __name__ == "__main__":
    run_tests()
    results = benchmark()
    show_plots(results)