#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : AdmmRegressionWithElastic.py
# @Author: linasun
# @Date  : 2020/5/7
# @Desc  : Admm方法求解带有L1/2正则项的线性回归
# @Desc  ：优化模型为：minimize1/2|A"w-y|^2+lambda|w|1_2

import numpy as np
from algorithmlibs.modellib.RegularLib import *
import datetime


class AdmmRegressionWithElastic():

    def __init__(self, maxIter=1000, tolerance=1e-10, alpha=1.0, beta=0.1, u=1e-5, lamb=1e-6):
        self.__iter = maxIter
        self.__tol = tolerance
        self.__alpha = alpha
        self.__beta = beta
        self.__u = u
        self.__lamb = lamb
        self.__x = None

    def fit(self, A, b):
        m = A.shape[0]
        n = A.shape[1]
        A = np.asmatrix(A)
        b = np.asmatrix(b)
        b = np.transpose(b)
        xT = np.dot(np.linalg.pinv(A), b)
        maxIter = self.__iter
        tolerance = self.__tol
        x0 = np.zeros((n, 1))
        xG = xT
        # Initializing optimization variables
        alpha = 1.0
        beta = 0.1
        gama = 0.1
        u = 1e-5
        lambda0 = 1e-6
        nIter = 0
        x = x0
        p = np.zeros((m, 1))
        y = np.zeros((m, 1))
        keep_going = 1
        timeSteps = np.zeros((maxIter, 1))
        errorSteps = np.zeros((maxIter, 1))
        errASteps = np.zeros((maxIter, 1))
        starttime = datetime.datetime.now()
        while keep_going and (nIter < maxIter):
            p = p + beta * (np.dot(A, x) - y);
            tmp = np.dot(A, x) + (b + p) / beta;
            y = (beta / (1 + beta)) * tmp;
            res = np.dot(A, x) - (y - p / beta)
            grad = np.dot(np.transpose(A), res)
            x = RegularRequest(x - u * grad, lambda0 * u * alpha / beta).soft() / (lambda0 * u * (1 - alpha) + 1)
            errorSteps[nIter] = np.linalg.norm(x - xG, ord=2) / np.linalg.norm(xG, ord=2)
            errASteps[nIter] = np.linalg.norm(np.dot(A, x) - b, ord=2) / np.linalg.norm(b, ord=2)
            endtime = datetime.datetime.now()
            timeSteps[nIter] = (endtime - starttime).microseconds / 1000
            if errorSteps[nIter] < tolerance and errASteps[nIter] < tolerance:
                keep_going = 0
            nIter += 1
            print("-----nIter--------", nIter)

        self.__x = x
        timeSteps = timeSteps[0:nIter]
        errorSteps = errorSteps[0:nIter]
        errASteps = errASteps[0:nIter]

    def predict(self, X):
        X_test = np.asmatrix(X)
        Y_test = np.dot(X_test, self.__x)
        return Y_test
