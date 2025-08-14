def counting_sort_for_radix(arr, exp):
    n = len(arr)
    output = [0] * n     # Output array
    count = [0] * 10     # Count array for digits 0-9

    # Count occurrences of digit at exp place
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1

    # Accumulate counts to get positions
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Build output array from right to left to maintain stability
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1

    # Copy output to arr
    for i in range(n):
        arr[i] = output[i]

def radix_sort(arr):
    max_val = max(arr)
    exp = 1  # Exponent (1,10,100,...)

    # Apply counting sort for each digit
    while max_val // exp > 0:
        counting_sort_for_radix(arr, exp)
        exp *= 10

arr = list(map(int, input("Enter non-negative numbers for Radix Sort: ").split()))
radix_sort(arr)
print("Sorted array:", arr)