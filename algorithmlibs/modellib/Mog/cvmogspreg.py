import numpy as np
import pandas as pd
from algorithmlibs.modellib.Mog.mogspreg import mogspreg
import random
from sklearn.model_selection import KFold


class cvmogspreg:
    def __init__(self, X, y):
        self.__X = X
        self.__y = y

    def fit(self, nfold=5, nlambda=3, k=3,maxiter=100,tol=1e-4, rho=1):
        n = self.__X.shape[0]
        p = self.__X.shape[1]
        # v = np.zeros(p)
        v = 0.1 * np.linalg.norm(self.__X, ord=2, axis=0)
        lambda_max0 = np.dot(np.transpose(self.__X), self.__y) / v
        lambda_max = np.max(np.abs(lambda_max0))
        if np.isnan(lambda_max):
            lambda_max=100
        lamb = np.logspace((np.log10(lambda_max) - 5), (np.log10(lambda_max)), nlambda)
        BETA = np.zeros((p, nlambda))
        W = np.zeros((n, nlambda))
        for i in range(0, nlambda):
            beta_value, Sigma2, Pik, Gamma, w_value = mogspreg(self.__X, self.__y, lamb[i], k, rho, maxiter,tol)
            BETA[:, i] = beta_value
            W[:, i] = w_value
        ind0 = (np.sum(BETA, 0) != 0)
        # if ind0.shape[0] >= 2:
        #     idx = np.where(ind0[1:ind0.shape[0]] == True)[0]#这句话有问题
        #     lamb = lamb[idx]
        #     nlambda = lamb.shape[0]
        #     BETA = BETA[:, idx]
        #     W = W[:, idx]

        # C-fold for choosing parameters
        cvid = np.mod(list(range(1, 100 + 1)), nfold)
        # cvid = random.sample(n,cvid,False)
        KF = KFold(n_splits=nfold)
        CVRSS = np.zeros((nfold, nlambda))
        CVBIC = np.zeros((nfold, nlambda))
        t = 0
        X = self.__X.values
        y = self.__y
        for train_index, test_index in KF.split(self.__X):
            X_train, X_test = X[train_index], X[test_index]
            y_train, y_test = y[train_index], y[test_index]
            beta = np.zeros((p, nlambda))
            for i in range(0, nlambda):
                print("i  ",i)
                beta0, Sigma00, Pik00, Gamma00, w_value00 = mogspreg(X_train, y_train, lamb[i], k, rho, maxiter,tol)
                beta[:, i] = beta0
            yhat = np.dot(X_test, beta)

            minus = yhat - np.transpose(np.tile(y_test, (nlambda, 1)))
            CVRSS[t, :] = np.sum(minus * minus, 0)
            # CVRSS[t] = np.sum(np.dot(yhat - y_test, yhat - y_test))
            p1 = beta.shape[0] - np.sum(beta == 0) - np.sum(beta == 1)
            CVBIC[t, :] = CVRSS[t, :] + p1 * np.log(n)
            t += 1
        meanRSS = np.mean(CVRSS, 0)
        meanBIC = np.mean(CVBIC, 0)


        return BETA, W, meanBIC, meanRSS, lamb
