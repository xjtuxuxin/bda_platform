#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : FeatureTool.py
# @Author: huan_liu
# @Date  : 2020/4/25
# @Desc  : 自动特征工程

import featuretools.variable_types as vtypes
import featuretools as ft
from algorithmlibs.preprocesslib.DataFrameValueDetection import *
from sklearn.preprocessing import LabelEncoder

# 自动特征工程算子
class FeatureToolRequest:

    def __init__(self, parameter, data_frame_enitity):

        self.__agg_primitives = parameter["agg_primitives"]
        self.__trans_primitives = parameter["trans_primitives"]
        self.__max_depth = int(parameter["max_depth"])

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        featureCol = self.__other_param.features_col
        labelCol = self.__other_param.label_col

        # 为当前数据增加索引
        app = self.__data_frame.reset_index()

        # 获取当前数据中的二值列，并标定为布尔型
        app_types = {}
        int_type = [ 'int8', 'int16', 'int32', 'int64', 'uint8', 'uint16', 'uint32', 'uint64']
        # Handle the Boolean variables:
        for col in app:
            # print(col)
            if (app[col].nunique() == 2) and (app[col].dtype in int_type):
                app_types[col] = vtypes.Boolean

        # Remove the `TARGET`

        if  labelCol[0] in app_types:
            del app_types[labelCol[0]]

        print('There are {} Boolean variables in the application data.'.format(len(app_types)))

        # Entity set with id applications
        es = ft.EntitySet(id='test')

        # Entities with a unique index
        es = es.entity_from_dataframe(entity_id='app', dataframe=app, index='index',
                                      variable_types=app_types)

        # Default primitives from featuretools
        default_agg_primitives = self.__agg_primitives
        default_trans_primitives = self.__trans_primitives

        # DFS with specified primitives
        # feature_names = ft.dfs(entityset=es, target_entity='app',
        #                        trans_primitives=default_trans_primitives,
        #                        agg_primitives=default_agg_primitives,
        #                        where_primitives=[], seed_features=[],
        #                        max_depth=2, n_jobs=-1, verbose=1,
        #                        features_only=True)

        feature_matrix, feature_names = ft.dfs(entityset=es, target_entity='app',
                                               agg_primitives=default_agg_primitives,
                                               trans_primitives=default_trans_primitives,
                                               n_jobs=1, verbose=1, features_only=False,
                                               max_depth=self.__max_depth, chunk_size=100)

        # # 增加自动特征编码的操作

        # 对使用LabelEncoder的列编码
        try:
            if feature_matrix[labelCol[0]].dtypes == 'object':
                le = LabelEncoder()
                feature_matrix[labelCol[0]] = le.fit_transform(feature_matrix[labelCol[0]])
            else:
                print("Label Don't need LabelEncoder!")
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_01"
            return output_map

        # 对使用bool的列编码为1,0
        try:
            for u in feature_matrix.columns:
                if feature_matrix[u].dtype == bool:
                    feature_matrix[u] = feature_matrix[u].astype('int')
            print("bool to int Success!")
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_02"
            return output_map

        # 对object列使用One-Hot的列编码
        try:
            feature_matrix = pd.get_dummies(data=feature_matrix)
            print("One HotEncoder Success!")
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_02"
            return output_map

        print("\n编码后特征 : \n", feature_matrix.columns.tolist())

        # 删除用到了label的列
        drop_cols = []
        for col in feature_matrix:
            if col == labelCol[0]:
                pass
            else:
                if labelCol[0] in col:
                    drop_cols.append(col)

        feature_matrix = feature_matrix[[x for x in feature_matrix if x not in drop_cols]]

        # # 删除index类别列
        # self.__data_frame = feature_matrix.drop(columns=['index'])
        self.__data_frame = feature_matrix

        # 重新计算编码后的特征列和标签列
        # 此处默认对原标签列的编码没有改变列名,
        try:
            newLabelCol = self.__other_param.label_col
            # 对编码后的列重新计算featurelist
            newFeatureCol = [i for i in self.__data_frame.columns.tolist() if i not in newLabelCol]
            # for fea in self.__data_frame.columns.tolist():
            #     if fea not in newLabelCol:
            #         newFeatureCol.append(fea)
            # m默认所有的特征列都已经处理
            newCat_features = []
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_03"
            return output_map

        # 创建新的other_param
        otherParameter = ParameterEntity(cat_features_col=newCat_features, features_col=newFeatureCol,
                                         label_col=newLabelCol, data_k_flod=self.__other_param.data_k_flod,
                                         data_k_flod_score=self.__other_param.data_k_flod_score)
        # 设置DataFrame的属性角色，包含类别列，特征列，标签列
        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                         otherParameter)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map

