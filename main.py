#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : PipelineFrameworkTestCase.py
# @Author: xin_xu
# @Date  : 2019/7/3
# @Desc  : 整个系统执行的入口
from frameworks.PipleineFramework import *
from sharedinstance.RedisInstance import *
import sys
import base64


def main():
    RedisInstance(sys.argv[1], sys.argv[2], sys.argv[3])
    pipeline_str = base64.b64decode(sys.argv[4])
    pipeline_json = json.loads(pipeline_str)
    run_pipeline(pipeline_json)


if __name__ == '__main__':
    main()

