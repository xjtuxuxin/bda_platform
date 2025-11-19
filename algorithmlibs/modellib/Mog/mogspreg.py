import numpy as np
import pandas as pd
from algorithmlibs.modellib.Mog.stepfunction import *
from algorithmlibs.modellib.Mog.spreg_fast_admm import *


def mogspreg(X, y, lamb, k, rho, maxiter,tol):
    n = X.shape[0]
    p = X.shape[1]
    res = y
    betaold = np.zeros(p)
    gamma = pd.DataFrame(np.random.rand(n, k))
    gamma2 = pd.DataFrame(np.sum(gamma, 1))
    gamma3 = np.tile(gamma2, k)
    gammavalue = gamma / gamma3
    for i in range(0, maxiter):
        print("iter ",i)

        pik, sigma2 = mstep(X, gammavalue, res, k)
        sigma22 = np.transpose(np.tile(pd.DataFrame(sigma2), n))
        w = np.sqrt(np.sum(gammavalue / sigma22, 1))
        w = n * w / np.sum(w)
        wtimes = np.tile(pd.DataFrame(w), X.shape[1])
        wX = X * wtimes
        wy = y * w
        beta = spreg_fast_admm(wX, wy, lamb, rho)
        res = y - np.dot(X, beta)
        # E 步
        gamma, llh = estep(res, sigma2, pik)
        # converge
        if np.sum(np.abs(betaold - beta)) < tol:
            break
        else:
            betaold = beta
    return beta, sigma2, pik, gamma, w
