#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : AdmmRegressionWithLinear.py
# @Author: linasun
# @Date  : 2020/5/23
# @Desc  : Admm方法求解正则项线性回归
# @Desc  ：优化模型为：minimize1/2|A"w-y|^2+lambda*alpha*|w|1+lambda*(1-alpha)*|w|2
#          或 minimize1/2|A"w-y|^2+lambda|w|1_2

import numpy as np
from algorithmlibs.modellib.RegularLib import *
import datetime
import pandas as pd


class AdmmRegressionWithLinear():

    def __init__(self, maxIter=100, tolerance=1e-10, alpha=1.0, beta=0.1, step=1e-5, lamb=0.1, key="L1/2"):
        self.__iter = maxIter
        self.__tol = tolerance
        self.__beta = beta
        self.__step = step
        self.__lamb = lamb
        self.__key = key
        self.__alpha = alpha
        self.__x = None

    def fit(self, A, b):
        m = A.shape[0]
        n = A.shape[1]
        # A = np.asmatrix(A)
        # b = np.asmatrix(b)
        # b = np.transpose(b)
        b = b.values
        xT = np.dot(np.linalg.pinv(A), b)
        maxIter = self.__iter
        tolerance = self.__tol
        x0 = np.zeros(n)
        xG = xT
        # Initializing optimization variables
        alpha = self.__alpha
        beta = self.__beta
        u = self.__step
        lambda0 = self.__lamb
        nIter = 0
        x = x0
        p = np.zeros(m)
        y = np.zeros(m)
        keep_going = 1
        timeSteps = np.zeros((maxIter, 1))
        errorSteps = np.zeros((maxIter, 1))
        errASteps = np.zeros((maxIter, 1))
        starttime = datetime.datetime.now()
        while keep_going and (nIter < maxIter):
            p = p + beta * (np.dot(A, x) - y)
            tmp = np.dot(A, x) + (b + p) / beta
            y = (beta / (1 + beta)) * tmp
            res = np.dot(A, x) - (y - p / beta)
            grad = np.dot(np.transpose(A), res)
            if self.__key == "L1/2":
                x = RegularRequest(x - u * grad, lambda0 * u / beta).half()
            if self.__key == "ElasticNet":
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
        # print("errAStem",errASteps)
        return x

    def get_value(self):
        return self.__x

    def predict(self, X):

        Y_test_array = np.dot(X, self.__x)
        Y_test = np.array(pd.Series(Y_test_array))
        return Y_test
