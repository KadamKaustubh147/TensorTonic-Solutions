import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    probabilites = [
        math.comb(n,i)*p**i*(1-p)**(n-i)
        for i in range(k+1)
    ]

    return {"pmf": probabilites[k], "cdf":sum(probabilites)}