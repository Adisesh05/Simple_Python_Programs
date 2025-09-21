# Matrix Multiplication in Python (without using external libraries)

# Function to multiply two matrices
def multiply_matrices(A, B):
    """
    Multiply two matrices A and B.
    A: m x n matrix
    B: n x p matrix
    Returns: m x p matrix as the result of A * B
    """
    
    # Number of rows in A and columns in B
    rows_A = len(A)           # m
    cols_A = len(A[0])        # n
    rows_B = len(B)           # n
    cols_B = len(B[0])        # p

    # Check if multiplication is possible (columns of A must match rows of B)
    if cols_A != rows_B:
        raise ValueError("Cannot multiply: number of columns of A must equal number of rows of B")

    # Initialize the result matrix with zeros (size: rows_A x cols_B)
    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

    # Perform the multiplication
    for i in range(rows_A):               # Loop over rows of A
        for j in range(cols_B):           # Loop over columns of B
            # Compute the dot product for cell (i, j)
            for k in range(cols_A):       # Loop over elements in the row of A / column of B
                result[i][j] += A[i][k] * B[k][j]
                # Each term A[i][k] * B[k][j] is added to result[i][j]

    return result

# Example usage:
A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [7, 8],
    [9, 10],
    [11, 12]
]

# Multiply A and B
C = multiply_matrices(A, B)

# Print the result matrix
print("Result of A x B:")
for row in C:
    print(row)