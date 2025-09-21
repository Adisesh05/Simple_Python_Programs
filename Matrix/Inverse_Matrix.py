# Inverse of a Square Matrix in Python (without NumPy)

def determinant(matrix):
    """
    Compute the determinant of a square matrix recursively.
    """
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]

    det = 0
    for j in range(n):
        minor = [row[:j] + row[j+1:] for row in matrix[1:]]
        det += ((-1) ** j) * matrix[0][j] * determinant(minor)
    return det

def cofactor_matrix(matrix):
    """
    Compute the cofactor matrix of a square matrix.
    """
    n = len(matrix)
    cofactors = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            # minor of element (i,j)
            minor = [row[:j] + row[j+1:] for idx, row in enumerate(matrix) if idx != i]
            cofactors[i][j] = ((-1) ** (i+j)) * determinant(minor)
    return cofactors

def transpose(matrix):
    """
    Transpose a matrix.
    """
    rows = len(matrix)
    cols = len(matrix[0])
    return [[matrix[i][j] for i in range(rows)] for j in range(cols)]

def inverse_matrix(matrix):
    """
    Compute the inverse of a square matrix using:
        inverse(A) = adj(A) / det(A)
    """
    det = determinant(matrix)
    if det == 0:
        raise ValueError("Matrix is singular and cannot be inverted")

    cofactors = cofactor_matrix(matrix)
    adjoint = transpose(cofactors)

    # Divide each element of adjoint by determinant
    n = len(matrix)
    inverse = [[adjoint[i][j] / det for j in range(n)] for i in range(n)]
    return inverse


# Example usage:
A = [
    [1, 2, 3],
    [0, 4, 5],
    [1, 0, 6]
]

inv_A = inverse_matrix(A)

print("Inverse of A:")
for row in inv_A:
    print(row)