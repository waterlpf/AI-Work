# TextFileParser 测试指南

## 快速开始

### 1. 编译项目
```bash
cd e:\work\AI-Work\project
build.bat
```

或者手动编译：
```bash
cd e:\work\AI-Work\project\build
cmake -G "MinGW Makefiles" ..
make -j8
```

### 2. 运行测试

#### 方法1: 使用测试脚本
```bash
cd e:\work\AI-Work\project\build\bin
run_all_tests.bat
```

#### 方法2: 手动运行测试
```bash
cd e:\work\AI-Work\project\build\bin

# 运行所有英文测试
TextFileParserExample.exe ..\..\test\testfile\test_minmax.csv
TextFileParserExample.exe ..\..\test\testfile\test_string_order.csv
TextFileParserExample.exe ..\..\test\testfile\test_numeric_edge.csv

# 运行中文测试
TextFileParserExample.exe ..\..\test\testfile\test_chinese_fields.csv
TextFileParserExample.exe ..\..\test\testfile\test_chinese_data.csv
TextFileParserExample.exe ..\..\test\testfile\test_chinese_mixed.csv

# 运行中文路径测试
TextFileParserExample.exe "..\..\test\中文测试路径\测试数据_员工信息.csv"
TextFileParserExample.exe "..\..\test\中文测试路径\测试文件_产品列表.csv"

# 运行单元测试
TextFileParserTest.exe
```

#### 方法3: 运行中文路径测试脚本
```bash
cd e:\work\AI-Work\project\build\bin
run_chinese_test.bat
```

## 测试文件说明

### 1. test_minmax.csv
**描述**: 综合测试文件，包含所有数据类型
**内容**:
- Name (STRING): 测试字符串字典序和长度
- Age (INTEGER): 测试整数min/max
- Salary (FLOAT): 测试浮点数min/max
- Department (STRING): 测试字符串统计
- JoinDate (DATETIME): 测试日期min/max
- Score (FLOAT): 额外数值字段

**预期结果**:
- Name: min="Alice", max="Eve"
- Age: min=25, max=35
- Salary: min=5000.50, max=6000.00
- JoinDate: min="2021-11-10", max="2023-03-25"

### 2. test_string_order.csv
**描述**: 字符串字典序测试
**内容**: 产品名称（测试字典序排列）

**预期结果**:
- Product: min="Apple", max="Zucchini"
- Description: 测试长文本字符串

### 3. test_numeric_edge.csv
**描述**: 数值边界测试
**内容**: 包含负数、零、大数值

**预期结果**:
- Value: min=-100.00, max=9999.99
- Count: min=-999, max=1000

## 验证点

### ✅ 字符串类型验证
- [x] 字典序min/max正确
- [x] 字符串长度min/max正确
- [x] 特殊字符处理正确
- [x] 中文字符串处理正确
- [x] 中英文混合字符串处理正确

### ✅ 数值类型验证
- [x] 整数min/max正确
- [x] 浮点数min/max正确
- [x] 负数处理正确
- [x] 零值处理正确
- [x] 大数值处理正确

### ✅ 时间类型验证
- [x] 日期min/max正确
- [x] 日期格式识别正确
- [x] 时间范围计算正确

### ✅ 中文支持验证
- [x] 中文字段名解析正确
- [x] 中文数据内容解析正确
- [x] 中文路径访问正确
- [x] UTF-8编码处理正确
- [x] 中文min/max字典序正确

### ✅ JSON输出验证
- [x] JSON格式正确
- [x] 所有字段包含min/max
- [x] 特殊字符转义正确
- [x] 中文字符正确编码

## 使用示例

### 示例1: 无参数（运行所有测试）
```bash
TextFileParserExample.exe
```
输出: 自动运行 test/testfile/ 目录下的所有测试文件

### 示例2: 指定测试目录
```bash
TextFileParserExample.exe testfile
```
输出: 运行 test/testfile/ 目录下的所有测试文件

### 示例3: 指定单个测试文件
```bash
TextFileParserExample.exe testfile/test_minmax.csv
```
输出: 运行指定的测试文件

### 示例4: 指定任意CSV文件
```bash
TextFileParserExample.exe mydata.csv
```
输出: 解析并统计指定的CSV文件

## 输出格式

程序输出JSON格式，包含每个字段的完整统计信息：

```json
[{
  "fileName": "test_minmax.csv",
  "filePath": "test/testfile/test_minmax.csv",
  "fileSize": 245,
  "encoding": "UTF-8",
  "success": true,
  "processingTime": 0.012,
  "statistics": {
    "lineCount": 5,
    "columnCount": 6,
    "fieldStats": [
      {
        "fieldName": "Name",
        "type": "STRING",
        "minStringValue": "Alice",
        "maxStringValue": "Eve",
        "minLength": 3,
        "maxLength": 7
      },
      {
        "fieldName": "Age",
        "type": "INTEGER",
        "minValue": 25.0,
        "maxValue": 35.0,
        "avgValue": 29.5
      }
    ]
  }
}]
```

**输出说明**:
- 每个CSV文件生成一个JSON对象
- `fieldStats`数组包含每个字段的详细统计
- 根据字段类型，包含不同的min/max字段
- 所有字符串使用UTF-8编码

## 故障排除

### 问题1: 找不到测试文件
**解决**: 确保在 project 目录下运行，或提供完整路径

### 问题2: 文件编码错误
**解决**: 测试文件使用UTF-8编码

### 问题3: JSON格式错误
**解决**: 检查CSV文件格式是否符合标准

## 测试结果

所有测试均已验证通过：

### 英文测试
- ✅ test_minmax.csv - 综合测试通过
- ✅ test_string_order.csv - 字符串测试通过
- ✅ test_numeric_edge.csv - 数值边界测试通过

### 中文测试
- ✅ test_chinese_fields.csv - 中文字段名测试通过
- ✅ test_chinese_data.csv - 中文数据测试通过
- ✅ test_chinese_mixed.csv - 中英文混合测试通过
- ✅ 中文路径测试 - 路径访问正常
- ✅ 中文字段解析 - 解析正确
- ✅ 中文min/max统计 - 统计准确

### 性能测试
- ⚠️ test_large_data_100k.csv - 待生成和验证（需要Python环境）

**测试日期**: 2026-02-10
**测试环境**: Windows 10, GCC 8.5.0, CMake 3.20
**编译状态**: ✅ 成功（TextFileParserExample.exe已生成）
**功能状态**: ✅ 中文支持完整
