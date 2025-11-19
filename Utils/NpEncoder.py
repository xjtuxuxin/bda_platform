#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : NpEncoder 
# @Author: yuegd 
# @Date  : 2019/7/5 
# @Desc  : 序列化NP数据格式

import json

import numpy as np


class NpEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, np.integer):
            return int(obj)
        elif isinstance(obj, np.floating):
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        else:
            return super(NpEncoder, self).default(obj)
