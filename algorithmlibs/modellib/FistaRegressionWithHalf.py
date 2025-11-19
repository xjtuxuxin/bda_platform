#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : FistaRegressionWithHalf.py
# @Author: huan_liu
# @Date  : 2019/7/31
# @Desc  : Fista方法求解带有L1/2正则项的线性回归
# @Desc  ：优化模型为：minimize1/2|A"w-y|^2+lambda|w|1_2

import numpy as np
from algorithmlibs.modellib.RegularLib import *


class FistaRegressionWithHalf():

    def __init__(self, maxIter=1000, tolerance=1e-10, eta=0.9, lamb=0.95):
        self.__iter = maxIter
        self.__tol = tolerance
        self.__eta = eta
        self.__lamb = lamb
        self.__x = None

    def fit(self, A, b):
        m = A.shape[0]
        n = A.shape[1]
        A = np.asmatrix(A)
        b = np.asmatrix(b)
        b = np.transpose(b)
        xT = np.dot(np.linalg.pinv(A), b)
        # Setting Parameters
        maxIter = 100
        tolerance = 1e-3
        lamb = 0.001
        thld = 1e-5
        step = 1e-3
        scala = 2
        endflag = 0
        buffnum = 20
        # Initial Parameters
        nIter = 0
        keep_going = 1
        tnew = 1
        # Setting Variables
        x = np.zeros((n, 1))
        z = x
        while keep_going and (nIter < maxIter):
            nIter += 1
            print("nIter : ", nIter)
            res_z = np.dot(A, z) - b
            grad = np.dot(np.transpose(A), res_z)
            t = tnew
            xold = x
            resold_x = np.dot(A, xold) - b
            x = RegularRequest(z - step * grad, lamb * step ).half()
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
            if err < thld:
                break
        self.__x = z

    def predict(self, X):
        X_test = np.asmatrix(X)
        Y_test = np.dot(X_test, self.__x)
        return Y_test
