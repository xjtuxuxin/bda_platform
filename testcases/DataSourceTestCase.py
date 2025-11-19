#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataSourceTestCase.py
# @Author: xin_xu
# @Date  : 2019/7/3
# @Desc  : 数据源测试用例
from algorithmproc.datasource.FileReadCSV import *
from algorithmproc.datasource.FileReadExcel import *
from algorithmproc.datasource.FileReadTXT import *
from algorithmproc.datasource.FileReadJson import *
from algorithmproc.datasource.FileReadXML import *
from algorithmproc.datasource.DatabaseReadMysql import *
from algorithmproc.datasource.DatabaseReadPostgresql import *
from algorithmproc.datasource.DatabaseReadOracle import *
from algorithmproc.datasource.DatabaseReadSQLServer import *
from common.ErrorCodeDefine import *


# 测试加载CSV文件
def file_read_csv_test():
    csv_req = FileReadCSVRequest(
        {"filePath": "http://202.117.13.226:8082/train.csv", "segment": ",", "firstRowNames": True})
    resp = csv_req.algorithm_process()
    if resp[ALGORITHM_EXECUTE_RESULT] == 0:
        error_code = resp[ALGORITHM_EXECUTE_ERROR_CODE]
        print(PIPELINE_ERROR_CODE[error_code])
    else:
        print(resp[OUTPUT_PORT_PREFIX + "01"].data_frame)


# 测试加载EXCEL文件
def file_read_excel_test():
    excel_req = FileReadExcelRequest({"filePath": "http://202.117.13.226:8082/train.xlsx","sheetName": "0", "firstRowNames": True})
    resp = excel_req.algorithm_process()
    if resp[ALGORITHM_EXECUTE_RESULT] == 0:
        error_code = resp[ALGORITHM_EXECUTE_ERROR_CODE]
        print(PIPELINE_ERROR_CODE[error_code])
    else:
        print(resp[OUTPUT_PORT_PREFIX + "01"].data_frame)


# 测试加载TXT文件
def file_read_txt_test():
    txt_req = FileReadTXTRequest({"filePath": "http://202.117.13.226:8082/train.txt", "segment": ",", "firstRowNames": True})
    resp = txt_req.algorithm_process()
    if resp[ALGORITHM_EXECUTE_RESULT] == 0:
        error_code = resp[ALGORITHM_EXECUTE_ERROR_CODE]
        print(PIPELINE_ERROR_CODE[error_code])
    else:
        print(resp[OUTPUT_PORT_PREFIX + "01"].data_frame)


# 测试加载JSON文件
def file_read_json_test():
    json_req = FileReadJSONRequest({"filePath": "http://202.117.13.226:8082/train.json"})
    resp = json_req.algorithm_process()
    if resp[ALGORITHM_EXECUTE_RESULT] == 0:
        error_code = resp[ALGORITHM_EXECUTE_ERROR_CODE]
        print(PIPELINE_ERROR_CODE[error_code])
    else:
        print(resp[OUTPUT_PORT_PREFIX + "01"].data_frame)


# 测试加载XML文件
def file_read_xml_test():
    xml_req = FileReadXMLRequest({"filePath": "http://202.117.13.226:8082/train.xml"})
    resp = xml_req.algorithm_process()
    if resp[ALGORITHM_EXECUTE_RESULT] == 0:
        error_code = resp[ALGORITHM_EXECUTE_ERROR_CODE]
        print(PIPELINE_ERROR_CODE[error_code])
    else:
        print(resp[OUTPUT_PORT_PREFIX + "01"].data_frame)


# 测试MySQL数据加载
def database_read_mysql_test():
    mysql_req = DatabaseReadMySQLRequest({"host": "202.117.13.226", "port":"8888", "user": "root", "password": "buzhidao", "database": "testdb", "sqlQuery": "select PassengerId from train"})
    resp = mysql_req.algorithm_process()
    if resp[ALGORITHM_EXECUTE_RESULT] == 0:
        error_code = resp[ALGORITHM_EXECUTE_ERROR_CODE]
        print(PIPELINE_ERROR_CODE[error_code])
    else:
        print(resp[OUTPUT_PORT_PREFIX + "01"].data_frame)


# 测试postgresql数据加载
def database_read_postgresql_test():
    postgresql_req = DatabaseReadPostgresqlRequest({"host": "202.117.13.226", "port":"5432", "user": "postgres", "password": "password", "database": "testdb", "sqlQuery": "select * from train"})
    resp = postgresql_req.algorithm_process()
    if resp[ALGORITHM_EXECUTE_RESULT] == 0:
        error_code = resp[ALGORITHM_EXECUTE_ERROR_CODE]
        print(PIPELINE_ERROR_CODE[error_code])
    else:
        print(resp[OUTPUT_PORT_PREFIX + "01"].data_frame)


# 测试oracle数据加载
def database_read_oracle_test():
    oracle_req = DatabaseReadOracleRequest({"url": "oradb.snnu.edu.cn:1521/oradb.snnu.edu.cn", "user":"USR_YWGL", "password": "snnu%ywgl2019", "sqlQuery": "select \"ID\" from IDC_U_SHAREDB.V_JX_JSPK "})
    resp = oracle_req.algorithm_process()
    if resp[ALGORITHM_EXECUTE_RESULT] == 0:
        error_code = resp[ALGORITHM_EXECUTE_ERROR_CODE]
        print(PIPELINE_ERROR_CODE[error_code])
    else:
        print(resp[OUTPUT_PORT_PREFIX + "01"].data_frame)


# 测试MSSQL数据加载
def database_read_mssql_test():
    mssql_req = DatabaseReadMsSQLRequest({"server": "192.168.1.103", "port": "1433", "user": "sa", "password": "sa", "database":"HighWayTMS", "sqlQuery": "select fullname from devices"})
    resp = mssql_req.algorithm_process()
    if resp[ALGORITHM_EXECUTE_RESULT] == 0:
        error_code = resp[ALGORITHM_EXECUTE_ERROR_CODE]
        print(PIPELINE_ERROR_CODE[error_code])
    else:
        print(resp[OUTPUT_PORT_PREFIX + "01"].data_frame)


# 测试主程序
def __main__():
    file_read_xml_test()


# 执行程序
__main__()
