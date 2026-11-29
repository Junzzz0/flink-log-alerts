@echo off
chcp 65001 >nul
echo ========================================
echo   清理项目编译文件
echo ========================================
echo.

echo 正在清理Maven编译文件...
call mvn clean

echo.
echo ========================================
echo   清理完成！
echo ========================================
echo.
echo 已删除的内容：
echo - target/ 目录（编译生成的.class文件）
echo - Maven缓存文件
echo.

pause

