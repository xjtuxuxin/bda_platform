# Train_ELM_OLS.py
# 2020-10-10 by linasun
import pandas as pd
from sklearn.model_selection import train_test_split
import numpy as np


class train_ELM_OLS:
    def __init__(self, X, y):
        self.__X = X
        self.__y = y

    def train(self, InitialWeight, InitialBias, optimal='MSE', tol=1e-5):
        row, col = self.__X.shape
        M = InitialWeight.shape[1]
        MaxUnitNum = M
        # 计算隐层节点输出矩阵
        Distance1 = np.dot(self.__X, InitialWeight)
        Distance2 = np.tile(InitialBias, (row, 1))
        Distance = Distance1 + Distance2
        HiddenUnitOut = 1. / (1 + np.exp(-Distance))
        VectorsSelectFrom = HiddenUnitOut
        dd = np.sum(self.__y * self.__y)
        # 初始化
        posSelected = []
        HiddenUnitOutSelected = []
        TrainErrHistory = []
        TrainCorrHistory = []
        WeightModel = []
        BiasModel = []
        W = []
        B = []
        for UnitNum in range(1, MaxUnitNum + 1):
            print("UnitNum ", UnitNum)
            # 计算各隐层节点输出矢量与目标输出矢量的夹角平方值
            PP = np.sum(np.power(VectorsSelectFrom, 2), 0)
            Denominator = dd * PP
            SelectedNum = len(posSelected)
            if SelectedNum > 0:
                lou = Denominator.shape
                Denominator[posSelected] = np.ones(SelectedNum)
            Angle = np.power(np.dot(self.__y, VectorsSelectFrom), 2) / Denominator
            # 选择具有最大投影的矢量，得到相应的数据中心
            pos = np.argmax(Angle)
            posSelected.append(pos)
            # 计算RBF网训练误差
            HiddenUnitOutSelected.append(HiddenUnitOut[:, pos])
            HiddenUnitOutEx = np.insert(np.transpose(HiddenUnitOutSelected), len(HiddenUnitOutSelected), np.ones(row),
                                        axis=1)
            W2Ex = np.dot(np.linalg.pinv(HiddenUnitOutEx), self.__y)
            W2 = W2Ex[0:UnitNum]
            B2 = W2Ex[UnitNum]
            W.append(W2)
            B.append(B2)
            # 计算ELM网络输出
            NetOut = np.dot(np.transpose(HiddenUnitOutSelected), W2) + np.tile(B2, (1, row))
            TrainError = self.__y - NetOut
            TrainSME = np.sum(np.power(TrainError, 2)) / row
            TrainErrHistory.append(TrainSME)
            TrainCorr = np.corrcoef(self.__y, NetOut)[0][1]
            TrainCorrHistory.append(TrainCorr)
            ImportantWeight = InitialWeight[posSelected]
            ImportantBias = InitialBias[posSelected]
            WeightModel.append(ImportantWeight)
            BiasModel.append(ImportantBias)
            if TrainSME < tol:
                break
            # Gram-Schmidt 正交化
            NewVector = VectorsSelectFrom[:, pos]
            ProjectionLen = np.dot(NewVector, VectorsSelectFrom) / np.sum(NewVector * NewVector)
            NewVector0 = NewVector.reshape(NewVector.shape[0], 1)
            Project0 = ProjectionLen.reshape(ProjectionLen.shape[0], 1)
            VectorsSelectFrom = VectorsSelectFrom - np.dot(NewVector0, np.transpose(Project0))
        # 选择最优模型
        if optimal == "MSE":
            MinIndex = TrainErrHistory.index(min(TrainErrHistory))
        if optimal == "Corr":
            MinIndex = TrainCorrHistory.index(min(TrainCorrHistory))
        Weight = WeightModel[MinIndex]
        Bias = BiasModel[MinIndex]
        W0 = W[MinIndex]
        B0 = B[MinIndex]

        return Weight, Bias, W0, B0
