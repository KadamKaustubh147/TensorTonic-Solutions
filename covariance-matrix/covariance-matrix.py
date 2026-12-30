import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    # print(np.cov(X))
    x= np.array(X)
    x_centered = x - np.mean(x, axis=0)
    result = np.dot(x_centered.T,x_centered) / (x.shape[0]-1)
    return result
    print(np.conv(X))
    # print(np.mean(x))
    # print(x.shape)