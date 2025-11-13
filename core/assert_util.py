class AssertUtil:
    """断言工具类，提供各种断言方法"""
    
    @staticmethod
    def assert_equal(actual, expected, message=None):
        """
        断言实际值等于期望值
        :param actual: 实际值
        :param expected: 期望值
        :param message: 断言失败消息
        """
        assert actual == expected, message or f"断言失败: 实际值 {actual} 不等于期望值 {expected}"
    
    @staticmethod
    def assert_not_equal(actual, expected, message=None):
        """
        断言实际值不等于期望值
        :param actual: 实际值
        :param expected: 期望值
        :param message: 断言失败消息
        """
        assert actual != expected, message or f"断言失败: 实际值 {actual} 等于期望值 {expected}"
    
    @staticmethod
    def assert_true(condition, message=None):
        """
        断言条件为True
        :param condition: 条件
        :param message: 断言失败消息
        """
        assert condition, message or f"断言失败: 条件 {condition} 不为True"
    
    @staticmethod
    def assert_false(condition, message=None):
        """
        断言条件为False
        :param condition: 条件
        :param message: 断言失败消息
        """
        assert not condition, message or f"断言失败: 条件 {condition} 不为False"
    
    @staticmethod
    def assert_is_none(actual, message=None):
        """
        断言实际值为None
        :param actual: 实际值
        :param message: 断言失败消息
        """
        assert actual is None, message or f"断言失败: 实际值 {actual} 不为None"
    
    @staticmethod
    def assert_is_not_none(actual, message=None):
        """
        断言实际值不为None
        :param actual: 实际值
        :param message: 断言失败消息
        """
        assert actual is not None, message or f"断言失败: 实际值为None"
    
    @staticmethod
    def assert_in(actual, expected, message=None):
        """
        断言实际值在期望值中
        :param actual: 实际值
        :param expected: 期望值（集合类型）
        :param message: 断言失败消息
        """
        assert actual in expected, message or f"断言失败: 实际值 {actual} 不在期望值 {expected} 中"
    
    @staticmethod
    def assert_not_in(actual, expected, message=None):
        """
        断言实际值不在期望值中
        :param actual: 实际值
        :param expected: 期望值（集合类型）
        :param message: 断言失败消息
        """
        assert actual not in expected, message or f"断言失败: 实际值 {actual} 在期望值 {expected} 中"
    
    @staticmethod
    def assert_contains(actual, expected, message=None):
        """
        断言期望值包含在实际值中（字符串或列表）
        :param actual: 实际值
        :param expected: 期望值
        :param message: 断言失败消息
        """
        if isinstance(actual, (str, list)):
            assert expected in actual, message or f"断言失败: 期望值 {expected} 不在实际值 {actual} 中"
        else:
            raise TypeError("实际值必须是字符串或列表类型")
    
    @staticmethod
    def assert_response_code(response, expected_code=200, message=None):
        """
        断言响应状态码
        :param response: 响应对象
        :param expected_code: 期望的状态码
        :param message: 断言失败消息
        """
        actual_code = response.status_code
        assert actual_code == expected_code, \
            message or f"断言失败: 响应状态码 {actual_code} 不等于期望的状态码 {expected_code}"
    
    @staticmethod
    def assert_response_contains(response, expected_content, message=None):
        """
        断言响应内容包含指定字符串
        :param response: 响应对象
        :param expected_content: 期望包含的内容
        :param message: 断言失败消息
        """
        response_text = response.text
        assert expected_content in response_text, \
            message or f"断言失败: 响应内容不包含 {expected_content}"
    
    @staticmethod
    def assert_json_key_exists(response, key, message=None):
        """
        断言JSON响应中包含指定的键
        :param response: 响应对象
        :param key: 期望的键
        :param message: 断言失败消息
        """
        try:
            json_data = response.json()
            assert key in json_data, message or f"断言失败: JSON响应中不包含键 {key}"
        except ValueError:
            raise AssertionError("响应不是有效的JSON格式")
    
    @staticmethod
    def assert_json_value_equal(response, key, expected_value, message=None):
        """
        断言JSON响应中指定键的值等于期望值
        :param response: 响应对象
        :param key: 键名
        :param expected_value: 期望的值
        :param message: 断言失败消息
        """
        try:
            json_data = response.json()
            actual_value = json_data.get(key)
            assert actual_value == expected_value, \
                message or f"断言失败: 键 {key} 的实际值 {actual_value} 不等于期望值 {expected_value}"
        except ValueError:
            raise AssertionError("响应不是有效的JSON格式")