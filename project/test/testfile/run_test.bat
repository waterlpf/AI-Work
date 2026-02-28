@echo off
chcp 65001 >nul
cd /d "e:\work\AI-Work\project\test\testfile"
"e:\work\AI-Work\project\build\bin\TextFileParserExample.exe" "test_chinese_fields.csv"
pause
