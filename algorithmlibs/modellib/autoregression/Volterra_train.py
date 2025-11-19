# 混沌时间序列的 Volterra 自适应预测 -- 训练部分
# % [Hn,len_filter] = Volterra_train(s_train, tau, m, p, Times)
# % 输入参数：    xn_train   训练样本(每一列为一个样本)
# %               dn_train   训练目标
# %               p          Volterra 级数阶数
# %               Times      最小二乘估计迭代次数
# % 输出参数：    Hn         最小二乘估计滤波器权矢量 Hn
# % 　　　　　    len_filter 权矢量长度
from algorithmlibs.modellib.autoregression.PhaSpa2VoltCoef import *
from algorithmlibs.modellib.autoregression.luotao_half_sparse_num import *
from sklearn.metrics import mean_squared_error
import numpy as np
import math


class Volterra_train:
    def __init__(self, xn_train, dn_train, p, key):
        self.__xn_train = xn_train
        self.__dn_train = dn_train
        self.__p = p
        self.__key = key

    def train(self):
        [h, Un] = PhaSpa2VoltCoef(self.__xn_train, self.__p).fit()

        k = 1
        X = np.zeros((k, np.transpose(Un).shape[1]))
        Err = np.zeros(k)
        for i in range(0, k):
            [x, err] = luotao_half_sparse_num(np.transpose(Un), np.transpose(self.__dn_train), self.__key).fit()
            X[i] = x
            Err[i] = err
        min_value = np.min(Err)
        index = np.argmin(Err)
        Hn = X[index]
        d_pred = np.dot(np.transpose(Hn), Un)
        RMSE = np.sqrt(mean_squared_error(d_pred, self.__dn_train))
        return Hn, RMSE
