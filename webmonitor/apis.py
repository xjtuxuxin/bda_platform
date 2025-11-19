#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : apis.py.py
# @Author: xin_xu
# @Date  : 2019/7/12
# @Desc  :
from frameworks.PipleineFramework import *
from Utils.FrameworkLogger import logger
from django.http import HttpResponse
import json


def submit(request):
    request.encoding = 'utf-8'
    print(request.method)
    if request.method == "GET":
        return HttpResponse("POST method should be use to submit a job!")
    else:
        logger.info("receive request body is : " + str(request.body))

        pipeline_json = json.loads(request.body)
        pipeline_end_status = run_pipeline(pipeline_json, {})
        response = dict()
        if pipeline_end_status == TASK_IS_SUCCESS:
            response["code"] = TASK_IS_SUCCESS
            response["desc"] = "Task execute success!"
        elif pipeline_end_status == TASK_IS_FAILED:
            response["code"] = TASK_IS_FAILED
            response["desc"] = "Task execute failure!"
        else:
            response["code"] = TASK_IS_STOPPED
            response["desc"] = "Task is force stopped!"
        return HttpResponse(json.dumps(response))

