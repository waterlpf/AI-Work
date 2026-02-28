<!-- 
 * @Author: pf.li pf.li@example.com
 * @Date: 2026-02-06 11:18:52
 * @LastEditors: pf.li pf.li@example.com
 * @LastEditTime: 2026-02-07 15:39:47
 * @FilePath: /AI-Work/project_rule_cpp.md
 * @Description: C++项目开发规范 - 基于gcc 8.3、C++11/C++14标准
-->

# C++项目开发规范

## 1. 开发环境要求

### 1.1 编译器要求
- **编译器**: GCC 8.3
- **C++标准**: C++11 和 C++14
- **构建系统**: CMake 3.22+

### 1.2 第三方库依赖
- **YAML解析**: yaml-cpp
- **JSON处理**: nlohmann/json
- **单元测试**: Google Test (gtest)

## 2. 项目结构规范

### 2.1 目录结构

```
项目根目录/
├── src/                    # 源代码目录
│   ├── core/              # 核心模块
│   ├── utils/             # 工具类
│   ├── parsers/           # 解析器模块
│   └── main.cpp          # 主程序入口
├── include/               # 头文件目录
│   ├── core/              # 核心头文件
│   ├── utils/             # 工具类头文件
│   └── parsers/           # 解析器头文件
├── tests/                 # 测试代码目录
├── docs/                  # 项目文档
├── config/                # 配置文件目录
├── build/                 # 构建输出目录
├── scripts/               # 构建脚本
├── CMakeLists.txt         # 主构建文件
└── README.md              # 项目说明
```

### 2.2 文件组织原则
- 头文件与源文件分离
- 按功能模块组织代码
- 每个模块有独立的命名空间
- 公共接口放在include目录

## 3. 编码规范

### 3.1 基本格式
- **缩进**: 4个空格，禁止使用Tab
- **行宽**: 不超过120字符
- **编码**: UTF-8
- **行尾**: Unix风格(LF)

### 3.2 命名规范

#### 3.2.1 文件命名
- **所有文件名必须使用小写字母**
- 头文件: `snake_case.h` (e.g., `file_parser.h`, `text_parser.h`)
- 源文件: `snake_case.cpp` (e.g., `file_parser.cpp`, `text_parser.cpp`)
- 测试文件: `original_name_test.cpp` (e.g., `file_parser_test.cpp`)
- **命名唯一性**: 文件名必须唯一，避免在不同目录下使用相同文件名
- **命名规范**: 使用描述性的小写蛇形命名，清晰表达文件功能

#### 3.2.2 类型命名
- **类名**: `PascalCase` (e.g., `FileParser`, `TextFileParser`)
- **结构体**: `PascalCase` (e.g., `ParserConfig`, `FileInfo`)
- **枚举**: `PascalCase` (e.g., `FileType`, `ParseStatus`)
- **枚举值**: `kPascalCase` (e.g., `kTextFile`, `kBinaryFile`)
- **类型别名**: `PascalCase` (e.g., `StringVector`, `FileMap`)
- **命名空间**: 小写蛇形命名 (e.g., `file_parser`, `core_utils`)

#### 3.2.3 变量命名
- **局部变量**: `snake_case` (e.g., `file_path`)
- **成员变量**: `snake_case_` (后缀下划线) (e.g., `buffer_size_`)
- **静态变量**: `s_snake_case` (前缀s_) (e.g., `s_instance_count`)
- **全局变量**: `g_snake_case` (前缀g_) (e.g., `g_config`)
- **常量**: `kPascalCase` (e.g., `kMaxBufferSize`)

#### 3.2.4 函数命名
- **普通函数**: `PascalCase` (e.g., `ParseFile`, `ValidateConfig`)
- **成员函数**: `PascalCase` (e.g., `GetFileSize`, `SetBufferSize`)
- **私有函数**: 小写蛇形命名 (e.g., `internal_parse`, `validate_input`)
- **静态函数**: `PascalCase` (e.g., `CreateInstance`, `GetDefaultConfig`)

#### 3.2.5 命名空间
- **项目命名空间**: `project_name` (小写)
- **模块命名空间**: `module_name` (小写)
- **内部命名空间**: `detail` 或 `internal`

## 4. 代码风格规范

### 4.1 头文件规范
```cpp
// 优先使用 #pragma once 进行头文件保护
#pragma once

// 包含顺序：系统头文件 -> 第三方库 -> 项目头文件
#include <vector>
#include <string>
#include <memory>

#include "yaml-cpp/yaml.h"
#include "nlohmann/json.hpp"

#include "project/core/common.h"

namespace project {
namespace module {

/**
 * @brief 文件解析器类
 * 
 * 负责解析文本文件和二进制文件，支持多种编码格式。
 * 使用RAII模式管理文件资源，确保异常安全。
 */
class FileParser {
public:
    /**
     * @brief 构造函数
     * @param config_path 配置文件路径，不能为空
     */
    explicit FileParser(const std::string& config_path);
    
    // 禁止拷贝构造和赋值
    FileParser(const FileParser&) = delete;
    FileParser& operator=(const FileParser&) = delete;
    
    /**
     * @brief 虚析构函数
     */
    virtual ~FileParser() = default;
    
    /**
     * @brief 解析文件
     * @param file_path 要解析的文件路径
     * @return bool 解析成功返回true，失败返回false
     */
    bool ParseFile(const std::string& file_path);
    
    /**
     * @brief 获取文件大小
     * @return size_t 文件大小，单位字节
     */
    size_t GetFileSize() const;
    
private:
    std::string config_path_;    // 配置文件路径
    int buffer_size_;            // 缓冲区大小
    std::unique_ptr<uint8_t[]> buffer_;  // 数据缓冲区
};

} // namespace module
} // namespace project
```

### 4.2 源文件规范
```cpp
// 包含对应的头文件
#include "project/module/file_parser.h"

// 其他包含
#include <fstream>
#include <memory>
#include <stdexcept>

namespace project {
namespace module {

FileParser::FileParser(const std::string& config_path)
    : config_path_(config_path)        // 配置文件路径
    , buffer_size_(kDefaultBufferSize) // 默认缓冲区大小
    , buffer_(std::make_unique<uint8_t[]>(buffer_size_))  // 分配缓冲区
{
    if (config_path.empty()) {
        throw std::invalid_argument("Config path cannot be empty");
    }
}

bool FileParser::ParseFile(const std::string& file_path)
{
    // 检查文件路径是否为空
    if (file_path.empty()) {
        return false;
    }
    
    // 打开文件流
    std::ifstream file_stream(file_path, std::ios::binary);
    if (!file_stream.is_open()) {
        return false;
    }
    
    // 读取文件内容到缓冲区
    file_stream.read(reinterpret_cast<char*>(buffer_.get()), buffer_size_);
    const auto bytes_read = file_stream.gcount();  // 实际读取的字节数
    
    return bytes_read > 0;
}

size_t FileParser::GetFileSize() const
{
    // 获取文件大小实现
    std::ifstream file_stream(config_path_, std::ios::binary | std::ios::ate);
    if (!file_stream.is_open()) {
        return 0;
    }
    
    return file_stream.tellg();
}

} // namespace module
} // namespace project
```

### 4.3 控制语句规范
```cpp
// if语句
if (condition) {
    // 执行语句
} else if (other_condition) {
    // 执行语句
} else {
    // 执行语句
}

// for循环
for (int i = 0; i < count; ++i) {
    // 循环体
}

// 范围for循环
for (const auto& item : container) {
    // 循环体
}

// while循环
while (condition) {
    // 循环体
}

// switch语句
switch (value) {
case 1:
    // case处理
    break;
case 2:
    // case处理
    break;
default:
    // 默认处理
    break;
}
```

## 5. 现代C++特性使用规范

### 5.1 C++11/14推荐特性

#### 5.1.1 智能指针
```cpp
// 优先使用智能指针
std::unique_ptr<Parser> parser = std::make_unique<TextParser>();
std::shared_ptr<Config> config = std::make_shared<Config>();

// 避免裸指针管理资源
// 错误：Parser* parser = new Parser();
```

#### 5.1.2 auto关键字
```cpp
// 简化复杂类型声明
auto result = parser->ParseFile(path);
for (const auto& item : items) {
    // 使用item
}

// 但不要过度使用auto
auto count = GetItemCount(); // 明确类型更好：int count = GetItemCount();
```

#### 5.1.3 lambda表达式
```cpp
// 简单的lambda
std::sort(items.begin(), items.end(), [](const auto& a, const auto& b) {
    return a.size() < b.size();
});

// 捕获列表明确指定
int threshold = 100;
auto filter = [threshold](const auto& item) {
    return item.size() > threshold;
};
```

#### 5.1.4 移动语义
```cpp
class DataContainer {
public:
    // 移动构造函数
    DataContainer(DataContainer&& other) noexcept
        : data_(std::move(other.data_))
    {
    }
    
    // 移动赋值运算符
    DataContainer& operator=(DataContainer&& other) noexcept {
        if (this != &other) {
            data_ = std::move(other.data_);
        }
        return *this;
    }
    
private:
    std::vector<int> data_;
};
```

### 5.2 禁止使用的特性
- **异常规范** (C++11已弃用)
- **原始数组** (使用std::array或std::vector)
- **C风格字符串** (使用std::string)
- **宏定义常量** (使用constexpr)

## 6. 内存管理规范

### 6.1 资源管理原则
- **RAII原则**: 资源获取即初始化
- **智能指针**: 优先使用std::unique_ptr和std::shared_ptr
- **避免内存泄漏**: 确保所有资源都有明确的释放点

### 6.2 缓冲区管理
```cpp
class Buffer {
public:
    explicit Buffer(size_t size) 
        : data_(std::make_unique<uint8_t[]>(size))
        , size_(size)
    {
    }
    
    // 自动管理内存，无需手动释放
    
private:
    std::unique_ptr<uint8_t[]> data_;
    size_t size_;
};
```

## 7. 错误处理规范

### 7.1 异常使用原则
- 只在真正异常情况下使用异常
- 构造函数失败应该抛出异常
- 接口设计要考虑异常安全

### 7.2 错误码设计
```cpp
enum class ParseResult {
    kSuccess = 0,
    kFileNotFound,
    kInvalidFormat,
    kMemoryError,
    kUnknownError
};

class Parser {
public:
    ParseResult Parse(const std::string& file_path);
};
```

### 7.3 断言使用
```cpp
#include <cassert>

void ProcessData(const Data& data) {
    // 前置条件检查
    assert(!data.empty());
    
    // 实现逻辑
}
```

## 8. 性能优化规范

### 8.1 避免不必要的拷贝
```cpp
// 使用const引用传递大对象
void ProcessLargeObject(const LargeObject& obj);

// 使用移动语义
LargeObject CreateObject() {
    LargeObject obj;
    // 初始化obj
    return obj; // 编译器会自动优化
}
```

### 8.2 预分配内存
```cpp
std::vector<int> data;
data.reserve(expected_size); // 预分配内存

for (int i = 0; i < expected_size; ++i) {
    data.push_back(i);
}
```

## 9. 构建配置规范

### 9.1 CMakeLists.txt基本结构
```cmake
cmake_minimum_required(VERSION 3.22)
project(ProjectName VERSION 1.0.0 LANGUAGES CXX)

# C++标准设置
set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# 编译器警告设置
if(CMAKE_CXX_COMPILER_ID STREQUAL "GNU")
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -Wall -Wextra -Wpedantic")
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -Werror")
endif()

# 查找依赖包
find_package(yaml-cpp REQUIRED)

# 包含目录
include_directories(
    ${CMAKE_SOURCE_DIR}/include
)

# 添加可执行文件
add_executable(main src/main.cpp)
target_link_libraries(main yaml-cpp)

# 添加测试
enable_testing()
add_subdirectory(tests)
```

### 9.2 编译选项
```cmake
# 调试版本
set(CMAKE_BUILD_TYPE Debug)
set(CMAKE_CXX_FLAGS_DEBUG "-g -O0")

# 发布版本  
set(CMAKE_BUILD_TYPE Release)
set(CMAKE_CXX_FLAGS_RELEASE "-O2 -DNDEBUG")

# 地址消毒器（调试时使用）
if(CMAKE_BUILD_TYPE STREQUAL "Debug")
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -fsanitize=address")
endif()
```

## 10. 测试规范

### 10.1 单元测试结构
```cpp
#include <gtest/gtest.h>
#include "project/parser/text_parser.h"

namespace project {
namespace test {

class TextParserTest : public ::testing::Test {
protected:
    void SetUp() override {
        parser_ = std::make_unique<TextParser>();
    }
    
    void TearDown() override {
        parser_.reset();
    }
    
    std::unique_ptr<TextParser> parser_;
};

TEST_F(TextParserTest, ParseValidFile) {
    EXPECT_TRUE(parser_->Parse("test.txt"));
}

TEST_F(TextParserTest, ParseInvalidFile) {
    EXPECT_FALSE(parser_->Parse("nonexistent.txt"));
}

} // namespace test
} // namespace project
```

### 10.2 测试覆盖率要求
- 核心模块测试覆盖率 ≥ 80%
- 公共接口必须有单元测试
- 边界条件和异常情况必须测试

## 11. 文档规范

### 11.1 代码注释要求

#### 11.1.1 类注释
每个类必须有详细的注释说明：
```cpp
/**
 * @brief 文件解析器类
 * 
 * 负责解析文本文件和二进制文件，支持多种编码格式。
 * 使用RAII模式管理文件资源，确保异常安全。
 * 
 * @note 该类是线程不安全的，多线程环境下需要外部同步
 * @see TextFileParser, BinaryFileParser
 */
class FileParser {
    // 类定义
};
```

#### 11.1.2 函数注释
每个函数必须有详细的注释：
```cpp
/**
 * @brief 解析指定文件
 * 
 * 该方法会打开文件，读取内容并进行解析处理。
 * 支持文本和二进制格式的文件解析。
 * 
 * @param file_path 要解析的文件路径，必须是有效路径
 * @param encoding 文件编码格式，默认为UTF-8
 * @return bool 解析成功返回true，失败返回false
 * @throws std::invalid_argument 如果文件路径为空
 * @throws std::runtime_error 如果文件读取失败
 */
bool ParseFile(const std::string& file_path, 
               const std::string& encoding = "UTF-8");
```

#### 11.1.3 变量注释
重要变量必须有注释说明：
```cpp
class DataProcessor {
private:
    std::string config_path_;    // 配置文件路径，用于读取处理配置
    int buffer_size_;            // 缓冲区大小，单位字节，默认4KB
    bool is_initialized_;        // 初始化标志，确保只初始化一次
    std::vector<int> data_cache_; // 数据缓存，用于临时存储处理结果
};
```

#### 11.1.4 复杂逻辑注释
复杂算法或业务逻辑需要详细注释：
```cpp
// 使用KMP算法进行字符串匹配，时间复杂度O(n+m)
// 预处理模式串，构建next数组
std::vector<int> BuildNextArray(const std::string& pattern) {
    std::vector<int> next(pattern.length(), 0);
    int j = 0;  // 前缀指针
    
    for (int i = 1; i < pattern.length(); ++i) {
        // 当字符不匹配时，回溯到next[j-1]位置
        while (j > 0 && pattern[i] != pattern[j]) {
            j = next[j - 1];
        }
        
        // 字符匹配，移动指针
        if (pattern[i] == pattern[j]) {
            ++j;
        }
        
        next[i] = j;
    }
    
    return next;
}
```

### 11.2 提交信息规范
```
[类型] 简要描述

详细描述：
- 修改内容1
- 修改内容2
- 修复问题描述

影响范围：
- 影响的模块或功能

测试建议：
- 需要进行的测试验证

类型包括：新增、修复、优化、重构、文档、测试
```


### 11.3 文件头注释规范
每个源文件和头文件必须有文件头注释：
```cpp
/**
 * @file file_parser.cpp
 * @brief 文件解析器实现文件
 * 
 * 实现FileParser类的具体功能，包括文件读取、解析和错误处理。
 * 
 * @author pf.li
 * @version 1.0
 * @date 2026-02-07
 */
```

## 12. 文件命名和唯一性规范

### 12.1 文件命名规则

#### 12.1.1 命名唯一性要求
- 项目中所有文件名必须唯一，避免命名冲突
- 不同模块的文件名不能相同，即使在不同目录下
- 使用模块前缀确保唯一性 (e.g., `core_utils.h`, `parser_utils.h`)

#### 12.1.2 文件名示例
```
// 正确的文件名示例
core/file_parser.h          // 核心文件解析器
core/file_parser.cpp
parser/text_parser.h        // 文本解析器  
parser/text_parser.cpp
parser/binary_parser.h      // 二进制解析器
parser/binary_parser.cpp
utils/string_utils.h        // 字符串工具
utils/string_utils.cpp
utils/file_utils.h          // 文件工具
utils/file_utils.cpp

// 错误的文件名示例（重复）
utils/parser.h              // 与parser模块冲突
core/utils.h                // 与utils模块冲突
```

### 12.2 头文件保护规范

#### 12.2.1 优先使用 #pragma once
```cpp
// 推荐使用 #pragma once
#pragma once

// 传统头文件保护（不推荐，除非必要）
#ifndef PROJECT_CORE_FILE_PARSER_H
#define PROJECT_CORE_FILE_PARSER_H
// ...
#endif // PROJECT_CORE_FILE_PARSER_H
```

#### 12.2.2 头文件保护宏命名规则（如使用）
```cpp
// 格式：PROJECT_MODULE_FILENAME_H
#ifndef PROJECT_CORE_FILE_PARSER_H
#define PROJECT_CORE_FILE_PARSER_H
// 必须与文件名保持一致
#endif // PROJECT_CORE_FILE_PARSER_H
```

## 附录：常用工具配置

### 代码格式化工具 (.clang-format)
```yaml
BasedOnStyle: Google
AccessModifierOffset: -4
AlignAfterOpenBracket: Align
AlignConsecutiveAssignments: false
AlignConsecutiveDeclarations: false
AlignEscapedNewlines: Left
AlignOperands: true
AlignTrailingComments: true
AllowAllParametersOfDeclarationOnNextLine: false
AllowShortBlocksOnASingleLine: false
AllowShortCaseLabelsOnASingleLine: false
AllowShortFunctionsOnASingleLine: None
AllowShortIfStatementsOnASingleLine: false
AllowShortLoopsOnASingleLine: false
AlwaysBreakAfterDefinitionReturnType: None
AlwaysBreakAfterReturnType: None
AlwaysBreakBeforeMultilineStrings: false
AlwaysBreakTemplateDeclarations: true
BinPackArguments: true
BinPackParameters: true
BraceWrapping:
  AfterClass: true
  AfterControlStatement: true
  AfterEnum: true
  AfterFunction: true
  AfterNamespace: true
  AfterObjCDeclaration: true
  AfterStruct: true
  AfterUnion: true
  BeforeCatch: true
  BeforeElse: true
  IndentBraces: false
  SplitEmptyFunction: false
  SplitEmptyRecord: false
  SplitEmptyNamespace: false
BreakBeforeBinaryOperators: None
BreakBeforeBraces: Allman
BreakBeforeInheritanceComma: false
BreakBeforeTernaryOperators: true
BreakConstructorInitializers: BeforeColon
BreakAfterJavaFieldAnnotations: false
BreakStringLiterals: true
ColumnLimit: 120
CommentPragmas: '^ IWYU pragma:'
CompactNamespaces: false
ConstructorInitializerAllOnOneLineOrOnePerLine: false
ConstructorInitializerIndentWidth: 4
ContinuationIndentWidth: 4
Cpp11BracedListStyle: true
DerivePointerAlignment: false
DisableFormat: false
ExperimentalAutoDetectBinPacking: false
FixNamespaceComments: true
ForEachMacros:
  - foreach
  - Q_FOREACH
  - BOOST_FOREACH
IncludeBlocks: Preserve
IncludeCategories:
  - Regex: '^<ext/'
    Priority: 2
  - Regex: '^<'
    Priority: 1
  - Regex: '.*'
    Priority: 3
IncludeIsMainRegex: '([-_](test|unittest))?$'
IndentCaseLabels: false
IndentWidth: 4
IndentWrappedFunctionNames: false
KeepEmptyLinesAtTheStartOfBlocks: false
MacroBlockBegin: ''
MacroBlockEnd: ''
MaxEmptyLinesToKeep: 1
NamespaceIndentation: None
ObjCBlockIndentWidth: 4
ObjCSpaceAfterProperty: false
ObjCSpaceBeforeProtocolList: true
PenaltyBreakAssignment: 2
PenaltyBreakBeforeFirstCallParameter: 1
PenaltyBreakComment: 300
PenaltyBreakFirstLessLess: 120
PenaltyBreakString: 1000
PenaltyExcessCharacter: 1000000
PenaltyReturnTypeOnItsOwnLine: 200
PointerAlignment: Left
ReflowComments: true
SortIncludes: true
SortUsingDeclarations: true
SpaceAfterCStyleCast: false
SpaceAfterTemplateKeyword: false
SpaceBeforeAssignmentOperators: true
SpaceBeforeParens: ControlStatements
SpaceInEmptyParentheses: false
SpacesBeforeTrailingComments: 1
SpacesInAngles: false
SpacesInContainerLiterals: true
SpacesInCStyleCastParentheses: false
SpacesInParentheses: false
SpacesInSquareBrackets: false
Standard: Cpp11
TabWidth: 4
UseTab: Never
```

