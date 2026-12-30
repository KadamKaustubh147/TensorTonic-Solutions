import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    if num_classes:
        if max(y) > num_classes:
            num_classes = max(y)+1
    else:
        num_classes = max(y)+1
        
    res = [[0]*num_classes for _ in range(len(y))]

    for i, arr in enumerate(res):
        res[i][y[i]] = 1

    return res