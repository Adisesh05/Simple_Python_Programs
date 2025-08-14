def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i  # Assume minimum is the first element of unsorted segment
        # Find the minimum element in remaining unsorted array
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j  # Update index of minimum element
        # Swap the found minimum element with the current element i
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
arr = list(map(int, input("Enter numbers for Selection Sort: ").split()))
selection_sort(arr)
print("Sorted array:", arr)