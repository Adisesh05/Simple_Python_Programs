# Sparse Matrix Multiplication in Python (manual implementation)
# We store each matrix as a dictionary: (row, col) -> value (only non-zero entries)

def to_sparse(matrix):
    """
    Convert a normal 2D list matrix into a sparse dictionary representation.
    Keys: (row_index, col_index)
    Values: non-zero element
    """
    sparse = {}
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if value != 0:  # Only store non-zero entries
                sparse[(i, j)] = value
    return sparse

def sparse_multiply(A, B, rows_A, cols_A, cols_B):
    """
    Multiply two matrices given in sparse format.
    A: sparse dictionary of shape rows_A x cols_A
    B: sparse dictionary of shape cols_A x cols_B
    Returns: dense result matrix (rows_A x cols_B)
    """

    # Initialize result with zeros
    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

    # Multiply only non-zero entries
    for (i, k), val_a in A.items():
        # For each non-zero in A at (i,k)
        for j in range(cols_B):
            if (k, j) in B:  # If corresponding element in B is non-zero
                val_b = B[(k, j)]
                result[i][j] += val_a * val_b  # Accumulate multiplication

    return result

# Example matrices
A = [
    [0, 0, 3],
    [4, 0, 0]
]

B = [
    [0, 5],
    [0, 0],
    [2, 0]
]

# Convert A and B to sparse format
sparse_A = to_sparse(A)
sparse_B = to_sparse(B)

# Multiply using sparse representation
rows_A, cols_A = len(A), len(A[0])
cols_B = len(B[0])

C = sparse_multiply(sparse_A, sparse_B, rows_A, cols_A, cols_B)

# Print the result
print("Result of A x B (sparse multiplication):")
for row in C:
    print(row)