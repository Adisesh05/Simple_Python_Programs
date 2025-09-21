# Determinant of a Square Matrix in Python

def determinant(matrix):
    """
    Compute the determinant of a square matrix recursively.
    """
    n = len(matrix)  # number of rows (and columns)

    # Base case: 1x1 matrix
    if n == 1:
        return matrix[0][0]

    # Base case: 2x2 matrix
    if n == 2:
        return matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]

    # General case: Laplace expansion along the first row
    det = 0
    for j in range(n):
        # Build the minor matrix (remove row 0 and column j)
        minor = [row[:j] + row[j+1:] for row in matrix[1:]]
        # Accumulate the cofactor expansion
        det += ((-1) ** j) * matrix[0][j] * determinant(minor)

    return det


# Example usage:
A = [
    [1, 2, 3],
    [0, 4, 5],
    [1, 0, 6]
]

print("Determinant of A:", determinant(A))