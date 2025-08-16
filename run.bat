@echo off
echo ========================================
echo        磁盘空间分析器启动器
echo ========================================
echo.

REM 检查Python是否安装
echo 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.6或更高版本
    echo 下载地址：https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

REM 检查依赖是否安装
echo 检查依赖包...
pip show humanize >nul 2>&1
if errorlevel 1 (
    echo 正在安装依赖包...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [错误] 依赖包安装失败
        echo.
        pause
        exit /b 1
    )
    echo 依赖包安装完成！
)

echo.
echo 启动程序...
python start_analyzer.py

if errorlevel 1 (
    echo [错误] 程序启动失败
    pause
)
