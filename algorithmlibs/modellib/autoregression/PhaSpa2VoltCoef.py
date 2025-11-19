# % 由相空间构造 Volterra 自适应 FIR 滤波器的输入信号矢量 Un
# % [Un, len_filter] = PhaSpa2VoltCoef(xn, p)
# % 输入参数：    xn           相空间中的点序列(每一列为一个点)
# %               p            Volterra 级数阶数
# % 输出参数：    Un           Volterra 自适应 FIR 滤波器的输入信号矢量 Un
# %              len_filter   FIR 滤波器长度
import numpy as np
import math


class PhaSpa2VoltCoef:
    def __init__(self, xn, p):
        self.__xn = xn
        self.__p = p

    def fit(self):
        m = self.__xn.shape[0]
        xn_cols = self.__xn.shape[1]
        # Un = np.empty((xn_cols + self.__p - 1, xn_cols))
        # Un[0] = np.ones(xn_cols)
        Un = np.ones((1, xn_cols))
        h_cols_1 = np.zeros(1)
        k = 1
        while (k < self.__p + 1):
            print(k)
            # del h
            h = np.zeros((1, k))
            i = 0

            #  当上一行最后一列数值达到m - 1结束循环
            while (h[i][-1] < m - 1):
                i += 1
                h = np.row_stack((h, np.zeros(k)))
                #   从后往前考察上一行每一列
                for j in range(k, 0, -1):
                    # 当上一行第 j 列数值达到 m-1 时，这一行的第 1 至第 j+1 列的数值均为上一行第 j+1 列数值加 1，其余不变
                    if (h[i - 1][j - 1] == m - 1):
                        h[i][0:j + 1] = (h[i - 1][j] + 1) * np.ones(j + 1)
                        h[i][j + 1: h.shape[1]] = h[i - 1][j + 1: h.shape[1]]
                        break
                    #  当上一行数值都没有达到 m-1 时，这一行第 1 列数值加 1，其余不变
                    else:
                        h[i][0] = h[i - 1][0] + 1
                        h[i][1: h.shape[1]] = h[i - 1][1: h.shape[1]]

            h_cols_1 = np.append(h_cols_1, h[:, 0])
            index = m - h
            index_rows = index.shape[0]
            index_cols = index.shape[1]
            array = np.zeros((index_rows, index_cols))
            un = np.zeros((index_rows, xn_cols))
            for q in range(0, xn_cols):
                vector = self.__xn[:, q]
                for u in range(0, index_rows):
                    for v in range(0, index_cols):
                        array[u][v] = vector[int(index[u][v] - 1)]
                un[:, q] = np.prod(array, 1)  # axis 2 is out of array of dimension 2
            Un = np.row_stack((Un, un))

            k += 1

        return h, Un
