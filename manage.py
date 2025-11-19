#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from Utils.FrameworkLogger import logger
from sharedinstance.RedisInstance import *
from sharedinstance.ConfigInstance import *


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'webmonitor.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # sys.argv = ['manage.py', 'runserver', '8000', '202.117.13.235', '6379', 'xjtu5862']
    # 获取前三个参数：文件名，参数，端口 ['manage.py', 'runserver', '8000']
    server_args = sys.argv[:3]
    # 获取第四，第五个参数为redis地址
    logger.info("redis address is :" + sys.argv[3] + ":" + sys.argv[4])
    RedisInstance(sys.argv[3], sys.argv[4], sys.argv[5])

    # 运行server
    execute_from_command_line(server_args)


if __name__ == '__main__':
    main()
