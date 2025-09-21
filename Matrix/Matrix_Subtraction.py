# Matrix Subtraction in Python (without external libraries)

def subtract_matrices(A, B):
    """
    Subtract two matrices A and B of the same dimensions.
    Returns: a new matrix where each element = A[i][j] - B[i][j]
    """

    # Number of rows and columns in A
    rows = len(A)
    cols = len(A[0])

    # Check if matrices have the same dimensions
    if rows != len(B) or cols != len(B[0]):
        raise ValueError("Matrices must have the same dimensions to be subtracted")

    # Initialize the result matrix with zeros
    result = [[0 for _ in range(cols)] for _ in range(rows)]

    # Perform element-wise subtraction
    for i in range(rows):             # Loop through rows
        for j in range(cols):         # Loop through columns
            result[i][j] = A[i][j] - B[i][j]  # Subtract corresponding elements

    return result


# Example usage:
A = [
    [5, 6, 7],
    [8, 9, 10]
]

B = [
    [1, 2, 3],
    [4, 5, 6]
]

C = subtract_matrices(A, B)

print("Result of A - B:")
for row in C:
    print(row)
