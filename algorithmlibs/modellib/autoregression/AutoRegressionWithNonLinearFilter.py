#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : AutoRegressionWithSparseLinear.py
# @Author: linasun
# @Date  : 2020/6/3
# @Desc  : 线性稀疏自回归求解时间序列
import matplotlib.pyplot as plt
import pandas as pd

from algorithmlibs.modellib.autoregression.Volterra_train import *


class AutoRegressionWithNonLinearFilter:
    def __init__(self, tau=6, m=6, p=5, key="L1/2"):
        self.__tau = tau
        self.__m = m
        self.__p = p
        self.__key = key
        self.__x = None

    def fit(self, data0):
        # 转换数据形式
        Un = pd.DataFrame(data0[0])
        dn_train = np.transpose(data0[1].reshape(-1, 1))[0]

        k = 1
        X0 = np.zeros((k, Un.shape[1]))
        Err = np.zeros(k)
        for i in range(0, k):
            [x, err] = luotao_half_sparse_num(Un, dn_train, self.__key).fit()
            X0[i] = x
            Err[i] = err
        min_value = np.min(Err)
        index = np.argmin(Err)
        Hn = X0[index]
        model = AutoModel(Hn, self.__p)
        # 预测部分
        # pre = predict(Hn, self.__p).fit(data0)
        return model


class AutoModel:
    def __init__(self, x, p):
        self.__x = x
        self.__p = p

    def x(self):
        return self.__x

    def p(self):
        return self.__p

    def predict(self, testdata):
        # 转换数据形式
        test_X = pd.DataFrame(testdata[0])
        test_Y = np.transpose(testdata[1].reshape(-1, 1))[0]
        num = test_Y.shape[0]
        test = test_X.values
        pre = np.dot(test, self.__x)
        # type = self.__type
        # pre = np.zeros(num)
        # test = test_X[0:1].values
        # pre[0] = np.dot(test, self.__x)
        # # 逐步预测
        # i = 0
        # while (i < num - 1):
        #     test = np.delete(test, 0)
        #     if (type == "scroll"):
        #         test = np.append(test, [test_Y[i]], 0)
        #     if (type == "delay"):
        #         test = np.append(test, [pre[i]], 0)
        #     pre[i + 1] = np.dot(test, self.__x)
        #     i += 1
        # 画出实际结果和预测的结果
        # plt.plot(pre, 'r', label='prediction')
        # plt.plot(test_Y, 'b', label='real')
        # plt.legend(loc='best')
        # plt.show()
        return pre

# class predict:
#     def __init__(self, x, p):
#         self.__x = x
#         self.__p = p
#
#     def fit(self, testdata):
#         # 转换数据形式
#         test_X = pd.DataFrame(testdata[0])
#         test_Y = np.transpose(testdata[1].reshape(-1, 1))[0]
#         num = test_Y.shape[0]
#         test = test_X.values
#         pre = np.dot(test, self.__x)
#         # type = self.__type
#         # pre = np.zeros(num)
#         # test = test_X[0:1].values
#         # pre[0] = np.dot(test, self.__x)
#         # # 逐步预测
#         # i = 0
#         # while (i < num - 1):
#         #     test = np.delete(test, 0)
#         #     if (type == "scroll"):
#         #         test = np.append(test, [test_Y[i]], 0)
#         #     if (type == "delay"):
#         #         test = np.append(test, [pre[i]], 0)
#         #     pre[i + 1] = np.dot(test, self.__x)
#         #     i += 1
#         # 画出实际结果和预测的结果
#         plt.plot(pre, 'r', label='prediction')
#         plt.plot(test_Y, 'b', label='real')
#         plt.legend(loc='best')
#         plt.show()
#         return pre
