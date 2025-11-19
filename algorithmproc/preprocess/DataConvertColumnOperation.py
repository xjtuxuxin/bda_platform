#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertColumnOperation.py
# @Author: liuhuan
# @Date  : 2019/10/11
# @Desc  : 对几列进行操作，生成新的列
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
from Utils.ValidateUtils import *

# 对CSV列间操作，生成新的列
class DataConvertColumnOperationRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__conditions = parameter["conditions"]
        self.__other_param = data_frame_enitity.other_param
    def algorithm_process(self):

        query_condition = ""

        dataset =  self.__data_frame

        if len(self.__conditions) == 0:
            # 如果没有要生成的列，则返回原来的dataframe
            new_dataframe = dataset
        elif len(self.__conditions) == 1:
            # 表示只有一个要生成列的条件，eval('new1 = 气温 + 湿度 + PM2P5' , inplace=True)
            query_condition = self.__conditions[0]
            #生成新的列
            new_dataframe = dataset.eval(query_condition, inplace=False)
        else:
            query_condition = query_condition +"\"\"\""
            for condition in self.__conditions:
                query_condition = query_condition + ".....:" + condition +" "

            query_condition = query_condition + "\"\"\""
            # 生成新的列
            new_dataframe = dataset.eval(query_condition, inplace=False)
        print(new_dataframe)
        #print(dataset)
        # 定义返回结果:o1定义原始的数据输出，o2定义过滤后的结果输出
        output_map = {}

        output_port_01 = DataFrameEntity(new_dataframe, new_dataframe.shape, new_dataframe.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
