import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    # row var makes sure that each column is treated as different variables and not the rows
    # lol column should be variables but here it is ulta
    covi = np.cov(X, rowvar=False)
    # find the standard deviations of the columns

    st = np.std(X, axis=0, ddof=1)

    # for i in range(covi.shape[0]):
    #     for j in range(covi.shape[1]):
    #         covi[i][j] = covi[i][j]/(st[i]*st[j])

    print(st.shape)
    print(st.T.shape)
    st = st.reshape(st.shape[0],1)
    new_st = st @ st.T

    print(new_st)
    return covi/new_st
    # return covi