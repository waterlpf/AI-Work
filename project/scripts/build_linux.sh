#!/bin/bash

# TextFileParser Linux构建脚本

echo "============================================"
echo "  TextFileParser Linux构建脚本"
echo "============================================"
echo ""

# 检查必要的工具
check_tool() {
    if ! command -v $1 &> /dev/null; then
        echo "错误: 未找到 $1，请先安装"
        exit 1
    fi
}

echo "1. 检查构建工具..."
check_tool cmake
check_tool g++
echo "   ✅ 构建工具检查通过"
echo ""

# 创建构建目录
echo "2. 创建构建目录..."
if [ -d "build" ]; then
    echo "   清理旧的构建目录..."
    rm -rf build
fi
mkdir build
cd build
echo "   ✅ 构建目录创建完成"
echo ""

# 生成Makefile
echo "3. 生成Makefile..."
cmake -G "Unix Makefiles" .. -DCMAKE_BUILD_TYPE=Release
echo "   ✅ Makefile生成完成"
echo ""

# 编译
echo "4. 编译项目..."
make -j$(nproc)
if [ $? -ne 0 ]; then
    echo "   ❌ 编译失败"
    exit 1
fi
echo "   ✅ 编译完成"
echo ""

# 运行测试
echo "5. 运行测试..."
if [ -f "bin/TextFileParserExample" ]; then
    echo "   测试1: 标准测试文件"
    ./bin/TextFileParserExample ../../test/testfile/test_minmax.csv
    echo ""
    
    echo "   测试2: 中文字段测试"
    ./bin/TextFileParserExample ../../test/testfile/test_chinese_fields.csv
    echo ""
    
    echo "   ✅ 测试完成"
else
    echo "   ❌ 找不到可执行文件"
    exit 1
fi

echo ""
echo "============================================"
echo "  构建完成！"
echo "============================================"
echo ""
echo "可执行文件位置: build/bin/TextFileParserExample"
echo ""
echo "使用示例:"
echo "  ./bin/TextFileParserExample ../../test/testfile/test.csv"
echo ""
