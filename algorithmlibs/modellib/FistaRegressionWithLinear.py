#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : FistaRegressionWithLinear.py
# @Author: linasun
# @Date  : 2020/5/23
# @Desc  : Fista方法求解正则项的线性回归
# @Desc  ：优化模型为：minimize1/2|A"w-y|^2+lambda*alpha*|w|1+lambda*(1-alpha)*|w|2
#          或minimize1/2|A"w-y|^2+lambda*|w|1/2

import numpy as np
from algorithmlibs.modellib.RegularLib import *
import pandas as pd

class FistaRegressionWithLinear():

    def __init__(self, maxIter=100, tolerance=1e-10, step=1e-5, lamb=0.1, key="L1/2", alpha=1.0, ):
        self.__iter = maxIter
        self.__tol = tolerance
        self.__step = step
        self.__lamb = lamb
        self.__key = key
        self.__alpha = alpha
        self.__x = 0

    def fit(self, A, b):
        m = A.shape[0]
        n = A.shape[1]
        b=b.values
        xT = np.dot(np.linalg.pinv(A), b)
        # Setting Parameters
        maxIter = self.__iter
        lamb = self.__lamb
        alpha = self.__alpha
        step =self.__step
        scala = 2
        buffnum = 20
        # Initial Parameters
        nIter = 0
        keep_going = 1
        tnew = 1
        # Setting Variables
        x = np.zeros(n)
        z = x
        while keep_going and (nIter < maxIter):
            nIter += 1
            print("nIter : ", nIter)
            res_z = np.dot(A, z) - b
            grad = np.dot(np.transpose(A), res_z)
            t = tnew
            xold = x
            resold_x = np.dot(A, xold) - b
            if self.__key =="L1/2":
                x = RegularRequest(z - step * grad, lamb * step ).half()
            if self.__key =="ElasticNet":
                x = RegularRequest(z - step * grad, lamb * step * alpha).soft() / (1 + (lamb * step * (1 - alpha)))
            res_x = np.dot(A, x) - b
            bosh = 0
            while True:
                if bosh > buffnum:
                    endflag = 1
                bosh += 1
                #  BackTacking
                h1 = pow(np.linalg.norm(res_x, ord=2), 2)
                h2 = pow(np.linalg.norm(res_z, ord=2), 2)
                h3 = 2 * np.dot(np.transpose(x - z), grad)
                h4 = pow(np.linalg.norm(x - z, ord=2), 2) / 2 / step
                if h1 < h2 + h3 + h4:
                    break
                step = step / scala
            while ((nIter % 10) == 0):
                step = 2 * step
                break
            tnew = 0.5 * (1 + math.sqrt(1 + 4 * t * t))
            z = x + (t - 1) / tnew * (x - xold)
            err = np.linalg.norm(np.dot(A, x) - b, ord=2)
            if err < self.__tol:
                break

        self.__x = z
        return z

    def get_value(self):
        return self.__x

    def predict(self, X):
        Y_test_array = np.dot(X, self.__x)
        Y_test = np.array(pd.Series(Y_test_array))
        return Y_test
