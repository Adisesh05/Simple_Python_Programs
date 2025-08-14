def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        key = arr[i]  # Current element to be placed
        j = i - 1
        # Move elements of arr[0..i-1], that are greater than key,
        # to one position ahead of their current position
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        # Place key after the element just smaller than it
        arr[j + 1] = key

arr = list(map(int, input("Enter numbers for Insertion Sort: ").split()))
insertion_sort(arr)
print("Sorted array:", arr)