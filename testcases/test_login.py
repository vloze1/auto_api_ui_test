import pytest
import allure
from core.request_handler import RequestHandler
from core.assert_util import AssertUtil

class TestLogin:
    """登录接口测试用例"""
    
    def setup_class(self):
        """测试类初始化"""
        self.request = RequestHandler()
    
    def teardown_class(self):
        """测试类清理"""
        self.request.close()
    
    @allure.feature("登录模块")
    @allure.story("成功登录")
    @pytest.mark.parametrize(
        "username, password, expected_code",
        [
            ("admin", "admin123", 200),  # 有效用户名和密码
            ("testuser", "test123", 200),  # 另一个有效用户
        ]
    )
    def test_login_success(self, username, password, expected_code):
        """
        测试成功登录场景
        :param username: 用户名
        :param password: 密码
        :param expected_code: 期望的状态码
        """
        with allure.step(f"发送登录请求: 用户名={username}, 密码=***"):
            url = "/api/login"
            data = {
                "username": username,
                "password": password
            }
            response = self.request.post(url, json=data)
        
        with allure.step("验证响应状态码"):
            AssertUtil.assert_response_code(response, expected_code)
        
        with allure.step("验证响应内容"):
            # 验证响应是JSON格式
            try:
                json_data = response.json()
                # 验证响应中包含token
                AssertUtil.assert_is_not_none(json_data.get("token"), "登录成功后应返回token")
                # 验证响应中包含用户信息
                AssertUtil.assert_json_key_exists(response, "userInfo", "登录成功后应返回用户信息")
                # 验证登录状态为成功
                AssertUtil.assert_equal(json_data.get("success"), True, "登录状态应为成功")
            except ValueError:
                pytest.fail("响应不是有效的JSON格式")
    
    @allure.feature("登录模块")
    @allure.story("登录失败")
    @pytest.mark.parametrize(
        "username, password, expected_code, expected_message",
        [
            ("admin", "wrongpassword", 401, "用户名或密码错误"),  # 密码错误
            ("nonexistent", "password123", 401, "用户不存在"),  # 用户不存在
            ("", "admin123", 400, "用户名不能为空"),  # 用户名为空
            ("admin", "", 400, "密码不能为空"),  # 密码为空
            (None, None, 400, "请求参数不完整")  # 参数缺失
        ]
    )
    def test_login_failure(self, username, password, expected_code, expected_message):
        """
        测试登录失败场景
        :param username: 用户名
        :param password: 密码
        :param expected_code: 期望的状态码
        :param expected_message: 期望的错误信息
        """
        with allure.step(f"发送登录请求(失败场景): 用户名={username}, 密码=***"):
            url = "/api/login"
            data = {
                "username": username,
                "password": password
            }
            # 过滤掉值为None的参数
            if username is None or password is None:
                data = {k: v for k, v in data.items() if v is not None}
            response = self.request.post(url, json=data)
        
        with allure.step("验证响应状态码"):
            AssertUtil.assert_response_code(response, expected_code)
        
        with allure.step("验证错误信息"):
            # 验证响应包含错误信息
            AssertUtil.assert_response_contains(response, expected_message)
            # 如果是JSON响应，验证错误字段
            try:
                json_data = response.json()
                # 验证登录状态为失败
                AssertUtil.assert_equal(json_data.get("success"), False, "登录状态应为失败")
                # 验证不包含token
                AssertUtil.assert_is_none(json_data.get("token"), "登录失败不应返回token")
            except ValueError:
                # 非JSON响应也可以接受，只要包含错误信息即可
                pass