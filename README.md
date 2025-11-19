
一. 需要在windows安装如下包，支持hive数据源：(windows下必选)

    1. 在windows上安装third_party/Microsoft Visual C++ Build Tools.exe 使得系统支持" Microsoft Visual C++ 14.0"

    2. venv环境下进入third_party目录，执行"pip install sasl-0.2.1-cp37-cp37m-win_amd64.whl"安装sasl

    3. 升级依赖包six：pip install --upgrade six -i https://pypi.tuna.tsinghua.edu.cn/simple

二. R包执行步骤，支持R：

    1.安装R：
      linux：
             yum install epel-release
             yum install R
      windows：在http://www.r-project.org下载R包安装

      注意：windows下需要手动配置R的环境变量，通过CMD窗口输入R可进行操作。

      在配置R的环境变量时，需要配置系统变量 R_USER=D:\Program Files\R\R-4.0.5\bin；R_HOME=D:\Program Files\R\R-4.0.5(根据实际的R版本配置)。

    2.安装R算法包multivariance
      linux：
            R（进入R）
            install.packages('multivariance')
      windows：
            R（进入R）
            install.packages('multivariance')

    3.安装R算法包bartMachine
      linux：
            R（进入R）
            install.packages('bartMachine')
       windows：
            R（进入R）
            install.packages('bartMachine')

三. 在windows环境下还需安装:(windows下必选)

    venv环境下进入third_party目录，执行"pip install rpy2-2.9.5-cp37-cp37m-win_amd64.whl"安装完成

四. torch CPU版安装：(必选)

    pip3 install torch==1.5.0+cpu torchvision==0.6.0+cpu -f https://download.pytorch.org/whl/torch_stable.html -i https://pypi.tuna.tsinghua.edu.cn/simple

五. 关于依赖包：(必选)

    1. 虚拟环境下生成requirements.txt
        (venv) $ pip freeze > requirements.txt

        注意：生成的requirements.txt需要将rpy2和sasl两项修改为
        rpy2==2.9.5
        sasl==0.2.1

    2. 虚拟环境安装依赖
        (venv) $ pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple --default-timeout=1000

        (有些包需要在pip install -r requirements.txt，不能用清华源)

六. 如果要支持Oracle的访问，需要在环境变量中配置OCI：(可选)

    OCI包：third_party/oci_instantclient_11_2.rar

    1. 下载：oci_instantclient_11_2.rar
    2. 解压到系统任意目录下
    3. 在系统环境变量path中添加此目录的路径
