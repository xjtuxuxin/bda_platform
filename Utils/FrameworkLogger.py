#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : FrameworkLogger.py
# @Author: xin_xu
# @Date  : 2019/7/2
# @Desc  : 日志打印

import logging

# create a log file
logger = logging.getLogger('AlgorithmFramework')
logger.setLevel(logging.DEBUG)

# create a handler, write the log info into it
# fh = logging.FileHandler('/var/log/AlgorithmFramework.log')
# fh.setLevel(logging.DEBUG)

# create another handler output the log though console
ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)

# 定义handler的输出格式
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
# fh.setFormatter(formatter)
ch.setFormatter(formatter)

# 给logger添加handler
# logger.addHandler(fh)
logger.addHandler(ch)
