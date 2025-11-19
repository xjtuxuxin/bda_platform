#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : luotao_half_sparse_num.py
# @Author: linasun
# @Date  : 2020/5/25
# @Desc  : This function solves L_{1/2} regularization problem using half thresholding algorithm.
# @Dsec  : min (1/2)*||Ax - y||^2 + lambda ||x||_{0.5}^{0.5}
# @Author: Xiangyu Chang(Likrain), Yao Wang and Zongben Xu
import numpy as np
import math
from algorithmlibs.modellib.RegularLib import *
from sklearn.metrics import mean_squared_error


class luotao_half_sparse_num:
    def __init__(self, A, y, key):
        self.__A = A
        self.__y = y
        self.__key = key

    def fit(self):
        m1 = self.__A.shape[1]
        mu = np.linalg.norm(self.__A, ord=2)
        A = self.__A / mu
        y = self.__y / mu
        # x1 = np.random.random(m1)
        x1 = np.zeros(m1)
        iter = 0
        reli = 1
        # lamb=[1e-5]
        lamb = np.random.random(1) * (1e-6)
        err = 1.0
        while (reli > (1E-8)) and (iter < 3000):
            print("iter", iter)
            x1_old = x1
            iter = iter + 1
            temp = y - np.dot(A, x1)
            grad1 = x1 + np.dot(np.transpose(A), temp)
            if self.__key == "L1":
                x1 = RegularRequest(grad1, lamb[0]).soft()
            if self.__key == "L1/2":
                x1 = RegularRequest(grad1, lamb[0]).half()

            reli = np.linalg.norm(x1 - x1_old)
            err = math.sqrt(mean_squared_error(y, np.dot(A, x1)))
        return x1, err
