#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : RedisSaveUtils.py
# @Author: xin_xu
# @Date  : 2019/7/9
# @Desc  : 将临时数据保存到redis中的方法
import json
import zlib, pickle
from Utils.DatetimeUtils import *
from sharedinstance.RedisInstance import *
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import *
from dataprocentity.EvaluationEntity import *
from dataprocentity.ModelEntity import *
from dataprocentity.ModelSaveEntity import *
from dataprocentity.DisplayEntity import *


# 获取pipeline是否已经被强制结束
def get_is_pipeline_force_stop(project_id, task_id):
    redis_instance = RedisInstance()
    redis_key = project_id + REDIS_KEY_SPLITER + task_id
    pipeline_force_stop = redis_instance.hget(redis_key, "pipeline_force_stop")
    return int(pipeline_force_stop)


# 先清除上次执行后的缓存
def clear_last_execution_cache(project_id, task_id):
    redis_instance = RedisInstance()

    redis_key = project_id + REDIS_KEY_SPLITER + task_id
    redis_instance.remove(redis_key)


# pipeline准备开始运行时，记录其基本运行情况信息
def save_pipeline_process_start_info(project_id, task_id, pipeline_json):
    redis_instance = RedisInstance()

    save_data = dict()

    # pipeline启动的时间
    pipeline_start_datetime = curDatetime()
    save_data["pipeline_start_time"] = pipeline_start_datetime

    # 算法的所有算子ID号，逗号隔开
    items_keys = ""
    for pipe_item in pipeline_json["pipeItems"]:
        item_key = pipe_item["key"]
        items_keys += item_key + ","
    items_keys = items_keys[:-1]
    save_data["pipeline_items_keys"] = items_keys

    # 算法任务pipeline原始字符串
    save_data["pipeline_json"] = json.dumps(pipeline_json)

    # 当前执行的算子的ID
    save_data["current_processing_item_key"] = ""

    # 当前已经执行结束的算子的IDs(逗号隔开的字符串)
    save_data["current_finished_items_keys"] = ""

    # -2表示正在运行，-1表示运行失败，1表示运行成功，2表示被强制停止
    save_data["pipeline_running_status"] = TASK_IS_RUNNING

    # pipeline执行的结束时间
    save_data["pipeline_end_time"] = ""

    # pipeline强制结束的标志位
    save_data["pipeline_force_stop"] = TASK_FORCE_STOP_FALSE

    redis_key = project_id + REDIS_KEY_SPLITER + task_id
    redis_instance.hmset(redis_key, save_data)


def save_pipeline_process_end_info(project_id, task_id, pipeline_end_status):
    redis_instance = RedisInstance()
    save_data = dict()

    # pipeline执行的结束时间
    pipeline_end_datetime = curDatetime()
    save_data["pipeline_end_time"] = pipeline_end_datetime

    # -2表示正在运行，-1表示运行失败，1表示运行成功，2表示被强制停止
    save_data["pipeline_running_status"] = pipeline_end_status

    redis_key = project_id + REDIS_KEY_SPLITER + task_id
    redis_instance.hmset(redis_key, save_data)


def save_pipeline_algorithm_processing_status(project_id, task_id, item_key):
    redis_instance = RedisInstance()

    redis_key = project_id + REDIS_KEY_SPLITER + task_id
    redis_instance.hset(redis_key, "current_processing_item_key", str(item_key))


# 存算法执行失败结果数据到redis
def save_pipeline_algorithm_fault_result(project_id, task_id, item_key, error_detail):
    redis_instance = RedisInstance()

    # 保存算子result == 0
    algorithm_result_data = dict()
    algorithm_result_data[ALGORITHM_EXECUTE_RESULT] = 0
    algorithm_result_data[ALGORITHM_EXECUTE_ERROR_DETAIL] = error_detail

    redis_key = project_id + REDIS_KEY_SPLITER + task_id
    redis_instance.hset(redis_key, item_key, json.dumps(algorithm_result_data))


# 保存算法执行成功结果数据到redis
def save_pipeline_algorithm_success_result(project_id, task_id, item_key, output_map):
    redis_instance = RedisInstance()

    redis_key = project_id + REDIS_KEY_SPLITER + task_id

    # 首先更新current_finished_items_keys字段(逗号隔开的字符串)
    current_finished_items_keys = redis_instance.hget(redis_key, "current_finished_items_keys")
    if current_finished_items_keys == "":
        current_finished_items_keys = str(item_key)
    else:
        current_finished_items_keys = current_finished_items_keys + "," + str(item_key)
    redis_instance.hset(redis_key, "current_finished_items_keys", current_finished_items_keys)

    # 接下来更新该算子的输出
    save_data = dict()
    for map_key in output_map.keys():
        # 保存result == 1
        if map_key == ALGORITHM_EXECUTE_RESULT:
            save_data[map_key] = 1
            continue

        # 如果是算子输出
        output_value = output_map[map_key]
        each_output_data = dict()
        if type(output_value) is DataFrameEntity:

            # 保存前100行数据(json格式)
            data_sample = output_value.data_frame.iloc[:20]
            print(data_sample)
            data_sample_json = data_sample.to_json(orient='records')
            each_output_data["data_sample"] = data_sample_json

            # 保存数据结构(逗号隔开)
            each_output_data["data_structs"] = str(output_value.data_struct[0]) + "," + str(output_value.data_struct[1])

            # 保存数据的表头名称
            column_names = ""
            for column_name in output_value.column_names:
                column_names += column_name + ","
            column_names = column_names[:-1]
            each_output_data["data_columns"] = column_names

            # 保存数据类型(json格式)
            data_type_json = output_value.column_types.to_json(orient='records')
            each_output_data["data_types"] = data_type_json

        elif type(output_value) is ModelEntity:
            # 保存模型的名称
            each_output_data["model_name"] = output_value.model_name

            # 保存模型的类型
            each_output_data["model_type"] = output_value.model_type

            # 保存模型使用的特征列
            if output_value.model_feature_col != NONE:
                feature_names = ""
                for feature_name in output_value.model_feature_col:
                    feature_names += feature_name + ","
                feature_names = feature_names[:-1]
                each_output_data["model_feature_names"] = feature_names
            else:
                each_output_data["model_feature_names"] = output_value.model_feature_col

            # 保存模型使用的标签列
            if output_value.model_label_col != NONE:
                label_names = ""
                for label_name in output_value.model_label_col:
                    label_names += label_name + ","
                label_names = label_names[:-1]
                each_output_data["model_label_names"] = label_names
            else:
                each_output_data["model_label_names"] = output_value.model_label_col

            # 保存模型使用的标签预测方法
            each_output_data["model_predict_label_method"] = output_value.model_predict_label_method

            # 保存模型使用的概率值预测方法
            each_output_data["model_predict_proba_method"] = output_value.model_predict_proba_method

        # 模型保存结果
        elif type(output_value) is ModelSaveEntity:
            each_output_data["model_name"] = output_value.model_param_name
            each_output_data["model_desc"] = output_value.model_param_desc
            each_output_data["model_type"] = output_value.model_type
            each_output_data["model_uri"] = output_value.model_uri

        #  模型评估输出结果，为json类型
        elif type(output_value) is EvaluationEntity:
            each_output_data['json'] = output_value.json

        #  模型评估输出结果，为json类型
        elif type(output_value) is DisplayEntity:
            each_output_data['data'] = output_value.json

        save_data[map_key] = each_output_data

    redis_instance.hset(redis_key, item_key, json.dumps(save_data))


# 当设置了bufferData字段为1时，则存储dataframe的全量数据
def save_pipeline_algorithm_full_data(project_id, task_id, item_key, output_map):
    redis_instance = RedisInstance()

    redis_key = project_id + REDIS_KEY_SPLITER + task_id + REDIS_KEY_SPLITER + item_key

    for map_key in output_map.keys():
        # 保存result == 1
        if map_key == ALGORITHM_EXECUTE_RESULT:
            continue

        # 如果是算子输出
        output_value = output_map[map_key]
        if type(output_value) is DataFrameEntity:
            data_frame_json = output_value.data_frame.to_json(orient='split')
            redis_instance.hset(redis_key, map_key, data_frame_json)

