@echo off
echo ======================================
echo TextFileParser Build Script
echo ======================================

echo.
echo Step 1: Creating build directory...
if not exist build mkdir build

echo.
echo Step 2: Generating Makefile with CMake...
cd build
cmake -G "MinGW Makefiles" ..
if errorlevel 1 (
    echo ERROR: CMake configuration failed!
    cd ..
    exit /b 1
)

echo.
echo Step 3: Building project...
mingw32-make -j8
if errorlevel 1 (
    echo ERROR: Build failed!
    cd ..
    exit /b 1
)

echo.
echo ======================================
echo Build completed successfully!
echo ======================================
echo.
echo Executables:
echo   - build\bin\TextFileParserExample.exe
echo   - build\bin\TextFileParserTest.exe
echo.

cd ..
