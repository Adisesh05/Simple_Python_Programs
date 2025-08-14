def quick_sort(arr, low, high):
    if low < high:
        # Partitioning index
        pi = partition(arr, low, high)
        # Recursively sort elements before partition and after
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

def partition(arr, low, high):
    pivot = arr[high]    # Choose the last element as pivot
    i = low - 1          # Index of smaller element
    for j in range(low, high):
        # If current element is smaller or equal to pivot
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  # Swap
    # Place pivot after the last smaller element
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

arr = list(map(int, input("Enter numbers for Quick Sort: ").split()))
quick_sort(arr, 0, len(arr) - 1)
print("Sorted array:", arr)