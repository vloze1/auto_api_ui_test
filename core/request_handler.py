import requests
import json
from config import get_base_url

class RequestHandler:
    """HTTP请求处理器，封装requests库的方法"""
    
    def __init__(self):
        """初始化请求会话"""
        self.session = requests.Session()
        self.base_url = get_base_url()
        
    def get(self, url, params=None, headers=None, **kwargs):
        """
        发送GET请求
        :param url: 请求URL（相对路径或完整URL）
        :param params: URL参数
        :param headers: 请求头
        :param kwargs: 其他请求参数
        :return: 响应对象
        """
        full_url = self._build_url(url)
        response = self.session.get(full_url, params=params, headers=headers, **kwargs)
        return self._log_response(response)
    
    def post(self, url, data=None, json=None, headers=None, **kwargs):
        """
        发送POST请求
        :param url: 请求URL（相对路径或完整URL）
        :param data: 表单数据
        :param json: JSON数据
        :param headers: 请求头
        :param kwargs: 其他请求参数
        :return: 响应对象
        """
        full_url = self._build_url(url)
        response = self.session.post(full_url, data=data, json=json, headers=headers, **kwargs)
        return self._log_response(response)
    
    def put(self, url, data=None, json=None, headers=None, **kwargs):
        """
        发送PUT请求
        :param url: 请求URL
        :param data: 表单数据
        :param json: JSON数据
        :param headers: 请求头
        :param kwargs: 其他请求参数
        :return: 响应对象
        """
        full_url = self._build_url(url)
        response = self.session.put(full_url, data=data, json=json, headers=headers, **kwargs)
        return self._log_response(response)
    
    def delete(self, url, params=None, headers=None, **kwargs):
        """
        发送DELETE请求
        :param url: 请求URL
        :param params: URL参数
        :param headers: 请求头
        :param kwargs: 其他请求参数
        :return: 响应对象
        """
        full_url = self._build_url(url)
        response = self.session.delete(full_url, params=params, headers=headers, **kwargs)
        return self._log_response(response)
    
    def _build_url(self, url):
        """\构建完整的URL"""
        if url.startswith(('http://', 'https://')):
            return url
        return f"{self.base_url.rstrip('/')}/{url.lstrip('/')}"
    
    def _log_response(self, response):
        """\记录响应信息"""
        print(f"请求URL: {response.url}")
        print(f"响应状态码: {response.status_code}")
        try:
            print(f"响应体: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
        except ValueError:
            print(f"响应体: {response.text}")
        return response
    
    def close(self):
        """关闭会话"""
        self.session.close()