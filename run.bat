@echo off
chcp 65001 >nul
echo ========================================
echo      16进制数值计数器
echo ========================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未检测到Python，请先安装Python 3.6或更高版本
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)

python "%~dp0hex_counter.py"
