# Adjoint (Adjugate) of a Square Matrix in Python

def minor(matrix, i, j):
    """
    Return the minor matrix after removing row i and column j.
    """
    return [row[:j] + row[j+1:] for idx, row in enumerate(matrix) if idx != i]

def determinant(matrix):
    """
    Recursively compute the determinant of a square matrix.
    """
    n = len(matrix)

    # Base case: 1x1 matrix
    if n == 1:
        return matrix[0][0]

    # Base case: 2x2 matrix
    if n == 2:
        return matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]

    # General case: Laplace expansion along first row
    det = 0
    for j in range(n):
        det += ((-1)**j) * matrix[0][j] * determinant(minor(matrix, 0, j))
    return det

def cofactor_matrix(matrix):
    """
    Compute the cofactor matrix of a square matrix.
    """
    n = len(matrix)
    cofactors = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            # Compute minor and then determinant
            minor_det = determinant(minor(matrix, i, j))
            cofactors[i][j] = ((-1)**(i+j)) * minor_det
    return cofactors

def transpose_matrix(matrix):
    """
    Transpose a matrix.
    """
    rows = len(matrix)
    cols = len(matrix[0])
    return [[matrix[i][j] for i in range(rows)] for j in range(cols)]

def adjoint_matrix(matrix):
    """
    Compute the adjoint (adjugate) of a square matrix.
    Steps: 
      1. Compute cofactor matrix 
      2. Transpose the cofactor matrix
    """
    return transpose_matrix(cofactor_matrix(matrix))


# Example usage:
A = [
    [1, 2, 3],
    [0, 4, 5],
    [1, 0, 6]
]

adj_A = adjoint_matrix(A)

print("Adjoint (Adjugate) of A:")
for row in adj_A:
    print(row)