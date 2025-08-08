import random
import time

SIZE = 10000
GROUP_SIZE = 5

comparison_count = 0  # global counter for comparisons


# Swap function
def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]


# Simple insertion sort for small groups
def insertion_sort(arr, left, right):
    global comparison_count
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        while j >= left and arr[j] > key:
            comparison_count += 1
            arr[j + 1] = arr[j]
            j -= 1
        # One extra comparison occurs when arr[j] <= key or j < left
        if j >= left:
            comparison_count += 1
        arr[j + 1] = key


# Partition around a pivot value
def partition(arr, left, right, pivot):
    global comparison_count

    # Find pivot index
    for i in range(left, right + 1):
        comparison_count += 1
        if arr[i] == pivot:
            break
    swap(arr, i, right)  # move pivot to end

    store_index = left
    for i in range(left, right):
        comparison_count += 1
        if arr[i] < pivot:
            swap(arr, store_index, i)
            store_index += 1

    swap(arr, store_index, right)  # move pivot to its final place
    return store_index


# Recursive Median of Medians function to find pivot
def median_of_medians(arr, left, right):
    n = right - left + 1

    if n <= GROUP_SIZE:
        insertion_sort(arr, left, right)
        return arr[left + n // 2]

    num_medians = (n + GROUP_SIZE - 1) // GROUP_SIZE
    medians = []

    for i in range(num_medians):
        sub_left = left + i * GROUP_SIZE
        sub_right = min(sub_left + GROUP_SIZE - 1, right)

        insertion_sort(arr, sub_left, sub_right)
        medians.append(arr[sub_left + (sub_right - sub_left) // 2])

    return median_of_medians(medians, 0, len(medians) - 1)


# Deterministic selection (Median of Medians)
def select_kth(arr, left, right, k):
    if left == right:
        return arr[left]

    pivot = median_of_medians(arr, left, right)
    pivot_index = partition(arr, left, right, pivot)

    if k == pivot_index:
        return arr[k]
    elif k < pivot_index:
        return select_kth(arr, left, pivot_index - 1, k)
    else:
        return select_kth(arr, pivot_index + 1, right, k)


if __name__ == "__main__":
    random.seed(time.time())

    arr = [random.randint(0, 100000) for _ in range(SIZE)]
    ith_smallest = []
    comparisons = []

    for i in range(1, SIZE + 1):
        temp = arr.copy()
        comparison_count = 0
        val = select_kth(temp, 0, SIZE - 1, i - 1)
        ith_smallest.append(val)
        comparisons.append(comparison_count)

    # Show first 10 results
    print("i\tValue\tComparisons")
    for i in range(10):
        print(f"{i+1}\t{ith_smallest[i]}\t{comparisons[i]}")
