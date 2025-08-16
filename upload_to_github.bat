@echo off
echo ========================================
echo     磁盘空间分析器 - GitHub上传助手
echo ========================================
echo.

REM 检查Git是否安装
git --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Git，请先安装Git
    echo 下载地址：https://git-scm.com/downloads
    echo 安装完成后重新运行此脚本
    echo.
    pause
    exit /b 1
)

echo ? Git已安装
echo.

REM 获取用户信息
set /p GITHUB_USERNAME="请输入您的GitHub用户名: "
set /p GITHUB_EMAIL="请输入您的邮箱: "

echo.
echo 正在配置Git用户信息...
git config --global user.name "%GITHUB_USERNAME%"
git config --global user.email "%GITHUB_EMAIL%"

echo.
echo 正在初始化Git仓库...
git init

echo.
echo 正在添加文件到暂存区...
git add .

echo.
echo 正在提交第一个版本...
git commit -m "Initial commit: 磁盘空间分析器 v2.0

- 基础版：简洁高效的磁盘空间分析工具
- 高级版：专业功能，支持导出和深度分析
- 支持中文界面，多线程扫描
- 实时搜索和排序功能
- 一键启动脚本"

echo.
echo 正在添加远程仓库...
git remote add origin https://github.com/%GITHUB_USERNAME%/disk-space-analyzer.git

echo.
echo 正在推送到GitHub...
git branch -M main
git push -u origin main

if errorlevel 1 (
    echo.
    echo [错误] 推送失败，可能的原因：
    echo 1. 仓库地址不正确
    echo 2. 需要GitHub身份验证
    echo 3. 网络连接问题
    echo.
    echo 请检查：
    echo - 确保已在GitHub上创建了名为 'disk-space-analyzer' 的仓库
    echo - 确保GitHub用户名正确
    echo - 如果使用HTTPS，可能需要输入GitHub密码或个人访问令牌
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo           上传成功！??
echo ========================================
echo.
echo 您的磁盘空间分析器已成功上传到GitHub！
echo 仓库地址：https://github.com/%GITHUB_USERNAME%/disk-space-analyzer
echo.
echo 接下来您可以：
echo 1. 访问仓库页面查看代码
echo 2. 创建Release版本
echo 3. 添加仓库描述和标签
echo 4. 分享给其他人使用
echo.
pause
