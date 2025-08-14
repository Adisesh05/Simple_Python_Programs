def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2  # Find midpoint
        left = arr[:mid]     # Divide left half
        right = arr[mid:]    # Divide right half

        merge_sort(left)     # Recursively sort left half
        merge_sort(right)    # Recursively sort right half

        i = j = k = 0  # Initialize pointers for left, right and merged array

        # Merge the sorted halves back into arr
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        # Copy any remaining elements of left
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        # Copy any remaining elements of right
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

arr = list(map(int, input("Enter numbers for Merge Sort: ").split()))
merge_sort(arr)
print("Sorted array:", arr)