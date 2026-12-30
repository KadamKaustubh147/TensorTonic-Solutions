import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here

    # return {'variance': np.var(x), 'standard_deviation': np.std(x)}
    variance = 0
    n = len(x)

    for num in x:
        variance += (num-np.mean(x))**2

    variance = variance/(n-1)

    return {"variance": float(variance), "standard_deviation": float(np.sqrt(variance))}
    