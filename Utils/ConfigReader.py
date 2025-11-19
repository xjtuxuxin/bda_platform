#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ConfigReader.py
# @Author: xin_xu
# @Date  : 2020/3/18
# @Desc  : 读取config.properties的配置
import os


class ConfigReader:

    def __init__(self):
        self.properties = {}
        try:
            parentPath = os.path.abspath(os.path.dirname(os.path.realpath(__file__)) + os.path.sep + "..")
            fopen = open(parentPath + "/config.properties", 'r')
            for line in fopen:
                line = line.strip()
                if line.find('=') > 0 and not line.startswith('#'):
                    strs = line.split('=')
                    self.properties[strs[0].strip()] = strs[1].strip()
        except Exception as e:
            raise e
        else:
            fopen.close()

    def get(self, key, default_value=''):
        if key in self.properties:
            return self.properties[key]
        return default_value

