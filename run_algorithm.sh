#!/usr/bin/bash
# python /usr/local/AlgorithmFrameworkPy/manage.py runserver 0.0.0.0:8000 "$redisIp" $redisPort $redisPassword
python /usr/local/AlgorithmFrameworkPy/main.py "$redisIp" $redisPort $redisPassword $pipelineJson
