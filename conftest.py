import pytest
import os
import shutil
from core.request_handler import RequestHandler
from utils.db_util import DBUtil

@pytest.fixture(scope="session")
def request_session():
    """
    提供一个全局的请求会话，用于所有测试用例
    :return: RequestHandler实例
    """
    request = RequestHandler()
    yield request
    request.close()

@pytest.fixture(scope="function")
def login_fixture(request_session):
    """
    登录夹具，用于需要登录的测试用例
    注意：这里使用模拟数据，实际项目中需要根据真实接口返回调整
    :param request_session: 请求会话
    :return: 登录后的token
    """
    # 发送登录请求
    url = "/api/login"
    data = {
        "username": "admin",
        "password": "admin123"
    }
    response = request_session.post(url, json=data)
    
    # 提取token（使用模拟的token，实际项目中应从响应中提取）
    # try:
    #     token = response.json().get("token")
    # except ValueError:
    #     pytest.fail("登录失败，无法获取token")
    
    # 由于是示例代码，返回模拟的token
    token = "mock_token_for_test"
    
    # 将token添加到请求头中
    request_session.session.headers.update({
        "Authorization": f"Bearer {token}"
    })
    
    yield token
    
    # 可选：登出操作
    # request_session.post("/api/logout")
    # 移除Authorization头
    request_session.session.headers.pop("Authorization", None)

@pytest.fixture(scope="function")
def db_connection():
    """
    数据库连接夹具，用于需要操作数据库的测试用例
    :return: DBUtil实例
    """
    db = DBUtil()
    db.connect()
    yield db
    db.close()

@pytest.fixture(scope="session", autouse=True)
def clean_reports_dir():
    """
    清理测试报告目录
    自动运行于每个测试会话开始前
    """
    reports_dir = os.path.join(os.path.dirname(__file__), "reports")
    allure_results_dir = os.path.join(reports_dir, "allure-results")
    
    # 如果allure-results目录存在，清空它
    if os.path.exists(allure_results_dir):
        print(f"清空测试报告目录: {allure_results_dir}")
        shutil.rmtree(allure_results_dir)
    
    # 重新创建allure-results目录
    os.makedirs(allure_results_dir, exist_ok=True)
    
    yield
    
    # 测试结束后，可以选择生成报告或进行其他清理操作
    # 注意：这部分通常在运行测试的脚本中执行

# 自定义命令行参数
def pytest_addoption(parser):
    """
    添加自定义命令行参数
    :param parser: 参数解析器
    """
    parser.addoption(
        "--env", 
        action="store", 
        default="dev", 
        help="指定测试环境: dev, test, prod"
    )
    parser.addoption(
        "--report-dir", 
        action="store", 
        default="reports/allure-results", 
        help="指定测试报告存储目录"
    )

@pytest.fixture(scope="session")
def env(request):
    """
    获取环境参数
    :param request: pytest请求对象
    :return: 环境名称
    """
    return request.config.getoption("--env")

@pytest.fixture(scope="session")
def report_dir(request):
    """
    获取报告目录参数
    :param request: pytest请求对象
    :return: 报告目录路径
    """
    return request.config.getoption("--report-dir")