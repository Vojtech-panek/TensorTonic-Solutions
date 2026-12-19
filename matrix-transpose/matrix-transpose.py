import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    matrix = np.array(A)

    rows, cols = matrix.shape

    inverted = [[0 for _ in range(rows)] for _ in range(cols)]

    for x in range(rows):
        for y in range(cols):
            inverted[y][x] = matrix[x][y]

    return np.array(inverted)