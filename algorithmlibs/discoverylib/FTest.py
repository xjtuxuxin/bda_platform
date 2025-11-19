import numpy as np
from scipy.stats import f

"""
/*
*  FTest         方差分析
 * @param Col1   检验样本一的列名
 * @param Col2   检验样本二的列名
 * @param alpha  检验水平，默认为0.05
 * @return       检验的p值及结论
 * @Des 用于两个样本均数差别的显著性检验
 * @The null hypothesis that no significant difference between the two sample means.
 * SunLina-XJTU
 * 2020-3-16
 *
 */
"""


class FTest:

    def __init__(self, data_frame, side=1):
        self.__data_frame = data_frame
        self.__side = side

    def process(self, col_1, col_2, alpha=0.05):
        data_frame = self.__data_frame  # 消除NAN
        data1 = data_frame[col_1].dropna().values
        data2 = data_frame[col_2].dropna().values
        f_value = np.var(data1) / np.var(data2)
        if f_value < 1:
            f_value = 1 / f_value
        df1 = len(data1) - 1
        df2 = len(data2) - 1
        if self.__side == 1:
            p_value = 1 - f.cdf(f_value, df1, df2)
        elif self.__side == 2:
            p_value = 1 - 2 * abs(0.5 - f.cdf(f_value, df1, df2))  # 双边检测
        else:
            p_value = 0
            print("Please Input Kind value : 1 or 2")
        if p_value > alpha:
            test = "Accept null hypothesis: No significant difference between the two sample means."
        else:
            test = "Reject null hypothesis: No significant difference between the two sample means."
        return p_value, test
