@echo off
chcp 65001 >nul
echo ========================================
echo   实时日志告警系统
echo ========================================
echo.

echo [1/3] 清理旧的编译文件...
call mvn clean

echo.
echo [2/3] 编译项目...
call mvn compile

echo.
echo [3/3] 运行系统...
echo.

REM 设置JVM参数以解决Java模块系统访问问题
set MAVEN_OPTS=--add-opens=java.base/java.lang=ALL-UNNAMED --add-opens=java.base/java.util=ALL-UNNAMED --add-opens=java.base/java.io=ALL-UNNAMED

call mvn exec:java -Dexec.mainClass="com.logalert.SimpleLogAlertSystem"

pause

