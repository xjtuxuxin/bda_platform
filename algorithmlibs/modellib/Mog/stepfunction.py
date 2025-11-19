import numpy as np
import pandas as pd
from numpy.linalg import cholesky


def mstep(X, gamma, res, k):
    n = X.shape[0]
    nk = np.sum(gamma, 0)
    pik = nk / n
    res2 = pd.DataFrame(res * res)
    gares = gamma * np.tile(res2, k)
    garessum = np.sum(gares, 0)
    sigma2 = garessum / nk
    return pik, sigma2


def factor(A, rho):
    [m, n] = A.shape
    if m >= n:
        L = cholesky(np.dot(np.transpose(A), A) + rho * np.eye(n))
    else:
        L = cholesky((1 / rho) * np.dot(A, np.transpose(A)) + np.eye(m))
    U = np.transpose(L)
    return L, U

def max_vector(x,t):
    n = x.size
    m = np.zeros(n)
    for idx in range(0, n):
        if x[idx] > t:
            m[idx] = x[idx]
        else:
            m[idx] =t
    return m

def shrinkage(x,kappa):
    absT = np.abs(kappa)
    if np.sum(absT) == 0:
        y = x
    else:
        y1 = max_vector(np.abs(x) - kappa, 0)
        y = np.multiply(np.sign(x), y1)
    return y

def objective(A,b,lamb,x,z):
    res = np.dot(A,x)-b
    s1 = np.sum(res*res)*(0.5)
    s2 = np.linalg.norm(z,1)
    p=s1+s2

def estep(res,sigma2,pik):
    n = res.shape[0]
    k=pik.shape[0]
    logRho = np.zeros((n,k))
    for i in range(0,k):
        tt=loggausspdf(res,0,sigma2[i])
        logRho[:,i]=tt
        logpik=np.transpose(pd.DataFrame(np.log(pik)))
    logRhonew = logRho+np.tile(logpik,(n,1))
    T = logsumexp(logRhonew,2)
    llh=np.sum(T)/n # loglikelihood
    logR = logRhonew - np.transpose(np.tile(T,(k,1)))
    gamma = np.exp(logR)
    return gamma,llh


def loggausspdf(X,mu,sigma2):
    X1=X-mu
    q = X1*X1 /sigma2
    c = np.log(2*np.pi*sigma2)
    y0 = (-1)*(c+q)/2
    return y0

def logsumexp(x,dim):
    m=x.shape[0]
    n=x.shape[1]
    y=np.zeros(m)
    for i in range(0,m):
        y[i]=max(x[i,:])
    x1=x - np.transpose(np.tile(y,(n,1)))
    s = y+np.log(np.sum(np.exp(x1),1))
    loc = np.where(np.isnan(y))
    length = loc[0].shape[0]
    if length>0:
        for i in range(0,length):
            s[i]=y[i]


    return s
