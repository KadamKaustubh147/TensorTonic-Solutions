from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    freq = Counter(x)
    max_freq = max(freq.values())

    mode = min(k for k, v in freq.items() if v == max_freq)

    return {
        "mean": float(np.mean(x)),
        "median": float(np.median(x)),
        "mode": float(mode)
    }