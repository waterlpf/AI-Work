@echo off
echo ============================================
echo  中文测试验证脚本
echo ============================================
echo.

echo 测试1: 中文字段名（应该正常显示）
echo ----------------------------------------
cd /d "e:\work\AI-Work\project\build\bin"
chcp 65001 >nul
"TextFileParserExample.exe" "..\..\test\testfile\test_chinese_fields.csv" | findstr "fieldName"
echo.

echo 测试2: 中文路径（可能有乱码）
echo ----------------------------------------
"TextFileParserExample.exe" "..\..\test\中文测试路径\测试数据_员工信息.csv" | findstr "fieldName"
echo.

echo ============================================
echo  测试完成！
echo ============================================
echo.
echo 注意：
echo - 测试1的fieldName应该显示中文
echo - 测试2的fieldName可能显示乱码（这是已知问题）
echo.
pause
