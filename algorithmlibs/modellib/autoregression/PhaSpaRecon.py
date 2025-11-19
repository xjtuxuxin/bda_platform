#!/usr/bin/python3
# -*- coding: utf-8 -*-
# 输入参数：     s          混沌序列
#              tau        重构时延
#               m          重构维数
#  输出参数：   xn         相空间中的点序列(每一列为相空间中一个点)
#              dn         一步预测的目标
import numpy as np
import math
from sklearn.metrics import mean_squared_error


class PhaSpaRecon:
    def __init__(self, s, tau, m):
        self.__s = s
        self.__tau = tau
        self.__m = m

    def fit(self):
        len = self.__s.shape[0]
        # xn = np.zeros((self.__m, len - 1 - (self.__m - 1) * self.__tau))
        # dn = np.zeros(len - 1 - (self.__m - 1) * self.__tau)
        xn = np.empty((self.__m, len - 1 - (self.__m - 1) * self.__tau))
        dn = np.empty(len - 1 - (self.__m - 1) * self.__tau)
        if (len - 1 - (self.__m - 1) * self.__tau < 1):
            print('err: delay time or the embedding dimension is too large!')
        else:
            # xn = np.zeros((self.__m, len - 1 - (self.__m - 1) * self.__tau))
            i = 1
            while (i < self.__m + 1):
                b = self.__s[(i - 1) * self.__tau: len - 1 - (self.__m - i) * self.__tau]
                xn[i-1] = b
                # xn[i-1]=self.__s[1+(i-1)*self.__tau : len-1-(self.__m-i)*self.__tau]
                i += 1
            dn = self.__s[1 + (self.__m - 1) * self.__tau: len]
        return xn, dn
