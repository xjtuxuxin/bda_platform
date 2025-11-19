#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : AutoRegressionWithSparseLinear.py
# @Author: linasun
# @Date  : 2020/6/23
# @Desc  : 线性稀疏自回归求解时间序列
import matplotlib.pyplot as plt
import pandas as pd

from algorithmlibs.modellib.autoregression.luotao_half_sparse_num import *


class AutoRegressionWithSparseLinear:

    def __init__(self, p=5, key="L1/2"):
        self.__p = p
        self.__key = key
        self.__x = None

    def fit(self, ArrayEntity):
        data0 = ArrayEntity
        # 转换数据形式
        A = pd.DataFrame(data0[0].reshape(-1, self.__p))
        y = np.transpose(data0[1].reshape(-1, 1))[0]
        # 自回归模型训练
        k = 1
        X = np.zeros((k, A.shape[1]))
        Err = np.zeros(k)
        for i in range(0, k):
            [x, err] = luotao_half_sparse_num(A, y, self.__key).fit()
            X[i] = x
            Err[i] = err
        min_value = np.min(Err)
        index = np.argmin(Err)
        model = AutoModel(X[index], self.__p)
        # 预测部分
        # pre = predict(X[index], self.__p, self.__type).fit(data0)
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
        test_X = pd.DataFrame(testdata[0].reshape(-1, self.__p))
        test_Y = np.transpose(testdata[1].reshape(-1, 1))[0]
        num = test_Y.shape[0]
        # 一步预测
        test = test_X.values
        pre = np.dot(test, self.__x)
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
#
#     def fit(self, testdata):
#         # 转换数据形式
#         test_X = pd.DataFrame(testdata[0].reshape(-1, self.__p))
#         test_Y = np.transpose(testdata[1].reshape(-1, 1))[0]
#         num = test_Y.shape[0]
#         # 一步预测
#         test = test_X.values
#         pre = np.dot(test, self.__x)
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
