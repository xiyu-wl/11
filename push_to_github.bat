@echo off
echo ========================================
echo RAG智能问答系统 - 推送到GitHub
echo ========================================
echo.

REM 检查是否已安装Git
where git >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未找到Git！
    echo 请先安装Git：https://git-scm.com/download/win
    pause
    exit /b 1
)

echo [1/6] 检查Git... OK
echo.

REM 检查是否已初始化Git仓库
if not exist .git (
    echo [2/6] 初始化Git仓库...
    git init
    if %errorlevel% neq 0 (
        echo [错误] Git初始化失败！
        pause
        exit /b 1
    )
    echo [2/6] 初始化Git仓库... OK
) else (
    echo [2/6] Git仓库已存在，跳过初始化
)
echo.

REM 配置用户信息
echo [3/6] 配置Git用户信息...
git config user.name "xiyu-wl"
git config user.email "xiyu-wl@users.noreply.github.com"
echo [3/6] 配置Git用户信息... OK
echo.

REM 添加所有文件
echo [4/6] 添加文件到暂存区...
git add .
if %errorlevel% neq 0 (
    echo [错误] 添加文件失败！
    pause
    exit /b 1
)
echo [4/6] 添加文件到暂存区... OK
echo.

REM 提交
echo [5/6] 提交更改...
git commit -m "Initial commit: RAG智能问答系统"
if %errorlevel% neq 0 (
    echo [提示] 可能没有新的更改，继续...
)
echo [5/6] 提交更改... OK
echo.

REM 检查远程仓库
git remote -v | findstr "origin" >nul
if %errorlevel% neq 0 (
    echo [6/6] 添加远程仓库...
    git remote add origin https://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@github.com/xiyu-wl/11.git
    if %errorlevel% neq 0 (
        echo [错误] 添加远程仓库失败！
        pause
        exit /b 1
    )
)

echo [6/6] 推送到GitHub...
git branch -M main
git push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo [成功] 项目已成功推送到GitHub！
    echo ========================================
    echo.
    echo 访问地址：https://github.com/xiyu-wl/11
) else (
    echo.
    echo ========================================
    echo [失败] 推送失败！
    echo ========================================
    echo.
    echo 如果遇到认证问题，请手动执行以下命令：
    echo.
    echo git remote set-url origin https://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@github.com/xiyu-wl/11.git
    echo git push -u origin main
)

echo.
pause
