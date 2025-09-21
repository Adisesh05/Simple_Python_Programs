# Transpose of a Matrix in Python (without external libraries)

def transpose_matrix(matrix):
    """
    Return the transpose of a given matrix.
    Transpose means rows become columns and columns become rows.
    """

    rows = len(matrix)          # Number of rows in the original matrix
    cols = len(matrix[0])       # Number of columns in the original matrix

    # Create a new matrix with swapped dimensions (cols x rows)
    transposed = [[0 for _ in range(rows)] for _ in range(cols)]

    # Fill the transposed matrix
    for i in range(rows):            # Loop through original rows
        for j in range(cols):        # Loop through original columns
            transposed[j][i] = matrix[i][j]  # Swap indices

    return transposed


# Example usage:
A = [
    [1, 2, 3],
    [4, 5, 6]
]

T = transpose_matrix(A)

print("Transpose of A:")
for row in T:
    print(row)
