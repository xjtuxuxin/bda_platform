import numpy as np
import scipy.linalg

def sigmoid(x):
    return 1. / (1 + np.exp(-x))

def logsigmoid(x):
    return np.log(1+np.exp(x*(-1)))*(-1)

def logdet(A):
    U = scipy.linalg.cholesky(A,False,overwrite_a=True)
    y = 2*np.sum(np.log(np.diagonal(U)))
    return y