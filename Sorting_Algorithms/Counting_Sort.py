def counting_sort(arr):
    max_val = max(arr)  # Find max value to define count array size
    count = [0] * (max_val + 1)  # Initialize count array

    # Store the count of each element
    for num in arr:
        count[num] += 1

    # Rebuild the sorted array by counting elements
    index = 0
    for i in range(len(count)):
        while count[i] > 0:
            arr[index] = i
            index += 1
            count[i] -= 1

arr = list(map(int, input("Enter non-negative numbers for Counting Sort: ").split()))
counting_sort(arr)
print("Sorted array:", arr)