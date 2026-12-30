import numpy as np
import math

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here
    matrix = np.array(matrix)
    return np.sort(np.linalg.eigvals(matrix))