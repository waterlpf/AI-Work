@echo off
echo ======================================
echo TextFileParser Test Runner
echo ======================================

echo.
echo Running all test files in test/testfile/...
echo.

if not exist ..\..\build\bin\TextFileParserExample.exe (
    echo ERROR: TextFileParserExample.exe not found!
    echo Please run build.bat first.
    exit /b 1
)

echo Test 1: test_minmax.csv
echo ----------------------------------------
..\..\build\bin\TextFileParserExample.exe test_minmax.csv
echo.

echo Test 2: test_string_order.csv
echo ----------------------------------------
..\..\build\bin\TextFileParserExample.exe test_string_order.csv
echo.

echo Test 3: test_numeric_edge.csv
echo ----------------------------------------
..\..\build\bin\TextFileParserExample.exe test_numeric_edge.csv
echo.

echo ======================================
echo All tests completed!
echo ======================================
