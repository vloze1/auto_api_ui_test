# API自动化测试框架

这是一个基于Python的接口自动化测试框架，支持HTTP接口测试，包含请求封装、用例管理、报告生成及数据库交互等核心功能。

## 环境要求

- Python 3.7+ 
- 推荐使用虚拟环境进行开发和测试

## 快速开始

### 1. 克隆或下载项目

### 2. 安装依赖

使用提供的批处理脚本快速设置环境：

```bash
# Windows系统
setup_env.bat
```

或者手动激活虚拟环境并安装依赖：

```bash
# 激活虚拟环境 (Windows)
test_venv\Scripts\activate.bat

# 激活虚拟环境 (Mac/Linux)
source test_venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

## 项目结构

```
api_auto_test/
├── config/                  # 配置文件目录
│   ├── __init__.py          # 配置加载模块
│   └── config.yaml          # 环境配置（包含域名、数据库连接信息等）
├── core/                    # 核心模块目录
│   ├── __init__.py          # 模块初始化
│   ├── request_handler.py   # 请求封装（实现GET/POST等HTTP方法的封装）
│   └── assert_util.py       # 断言工具类（提供通用的断言方法）
├── reports/                 # 测试报告目录
│   ├── allure-report/       # allure最终生成的HTML报告目录
│   └── allure-results/      # allure报告临时数据存储目录
├── testcases/               # 测试用例目录
│   ├── __init__.py          # 模块初始化
│   └── test_login.py        # 登录接口测试用例
├── utils/                   # 工具类目录
│   ├── __init__.py          # 模块初始化
│   └── db_util.py           # 数据库工具类（封装数据库连接、查询、关闭等操作）
├── conftest.py              # pytest全局夹具配置文件
├── run_test.py              # 测试运行入口
├── requirements.txt         # 项目依赖包清单
├── setup_env.bat            # 环境设置批处理脚本
└── README.md                # 项目说明文档
```

## 运行测试

### 使用run_test.py脚本（推荐）

```bash
# 基本用法 - 在默认环境下运行所有测试
python run_test.py

# 指定环境运行测试
python run_test.py --env test

# 运行特定测试文件
python run_test.py --test-case testcases/test_login.py

# 运行带有特定标记的测试
python run_test.py --marker smoke

# 生成Allure报告
python run_test.py --generate-report

# 生成并打开Allure报告
python run_test.py --open-report

# 清理之前的报告
python run_test.py --clean
```

### 直接使用pytest

```bash
# 运行所有测试
pytest

# 运行特定测试文件
pytest testcases/test_login.py

# 生成Allure报告数据
pytest --alluredir=reports/allure-results

# 查看生成的Allure报告
allure serve reports/allure-results
```

## 配置文件说明

在`config/config.yaml`文件中可以配置不同环境的参数：

```yaml
# 环境配置
environments:
  dev:
    base_url: "http://dev-api.example.com"  # 开发环境URL
    db:                                     # 数据库配置
      host: "localhost"
      port: 3306
      user: "root"
      password: "password"
      database: "test_db"
  test:
    base_url: "http://test-api.example.com"  # 测试环境URL
    # 其他环境配置...

# 当前激活的环境
active_env: "dev"
```

## 编写测试用例

测试用例应放在`testcases`目录下，使用pytest的风格编写：

```python
import pytest
import allure
from core.request_handler import RequestHandler
from core.assert_util import AssertUtil

class TestExample:
    """示例测试类"""
    
    def setup_class(self):
        """测试类初始化"""
        self.request = RequestHandler()
    
    def teardown_class(self):
        """测试类清理"""
        self.request.close()
    
    @allure.feature("示例模块")
    @allure.story("示例场景")
    @pytest.mark.parametrize(
        "param1, param2, expected",
        [
            ("value1", "value2", 200),
            ("value3", "value4", 200),
        ]
    )
    def test_example(self, param1, param2, expected):
        """示例测试用例"""
        with allure.step(f"发送请求: param1={param1}, param2={param2}"):
            response = self.request.get("/api/example", params={"param1": param1, "param2": param2})
        
        with allure.step("验证响应状态码"):
            AssertUtil.assert_response_code(response, expected)
        
        # 其他断言...
```

## 使用数据库工具

```python
from utils.db_util import DBUtil

# 方式1：使用上下文管理器
with DBUtil() as db:
    result = db.execute_query("SELECT * FROM users WHERE id = %s", (1,))
    # 处理查询结果...

# 方式2：直接使用
 db = DBUtil()
 try:
    db.connect()
    result = db.execute_query("SELECT * FROM users")
    # 处理查询结果...
 finally:
    db.close()
```

## 注意事项

1. 运行测试前请确保配置文件中的环境信息正确
2. 如需使用Allure报告功能，请先安装Allure命令行工具
3. 测试用例中使用的接口可能需要根据实际项目进行调整
4. 数据库相关操作需要确保数据库服务可用且配置正确