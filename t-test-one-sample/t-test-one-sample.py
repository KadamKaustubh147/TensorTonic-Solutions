import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    s = np.std(x, ddof=1)

    print(np.sqrt(len(x)))
    t = (np.mean(x) - mu0)*np.sqrt(len(x))/s

    return t