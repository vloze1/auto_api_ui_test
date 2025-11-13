import pymysql
from pymysql.cursors import DictCursor
from config import get_db_config

class DBUtil:
    """数据库工具类，封装数据库操作"""
    
    def __init__(self):
        """初始化数据库连接配置"""
        self.db_config = get_db_config()
        self.conn = None
        self.cursor = None
    
    def connect(self):
        """
        建立数据库连接
        :return: 数据库连接对象
        """
        if not self.conn:
            try:
                self.conn = pymysql.connect(
                    host=self.db_config.get('host', 'localhost'),
                    port=self.db_config.get('port', 3306),
                    user=self.db_config.get('user', 'root'),
                    password=self.db_config.get('password', ''),
                    database=self.db_config.get('database', ''),
                    charset='utf8mb4',
                    cursorclass=DictCursor
                )
                print(f"成功连接到数据库: {self.db_config.get('host')}:{self.db_config.get('port')}/{self.db_config.get('database')}")
            except Exception as e:
                print(f"数据库连接失败: {str(e)}")
                raise
        return self.conn
    
    def get_cursor(self):
        """
        获取游标对象
        :return: 游标对象
        """
        if not self.cursor:
            self.connect()
            self.cursor = self.conn.cursor()
        return self.cursor
    
    def execute_query(self, sql, params=None):
        """
        执行查询SQL
        :param sql: SQL语句
        :param params: SQL参数
        :return: 查询结果
        """
        try:
            cursor = self.get_cursor()
            cursor.execute(sql, params)
            result = cursor.fetchall()
            print(f"执行查询SQL: {sql}, 参数: {params}, 结果数量: {len(result)}")
            return result
        except Exception as e:
            print(f"执行查询SQL失败: {str(e)}")
            raise
    
    def execute_update(self, sql, params=None):
        """
        执行更新SQL（插入、更新、删除）
        :param sql: SQL语句
        :param params: SQL参数
        :return: 影响的行数
        """
        try:
            self.connect()
            cursor = self.get_cursor()
            affected_rows = cursor.execute(sql, params)
            self.conn.commit()
            print(f"执行更新SQL: {sql}, 参数: {params}, 影响行数: {affected_rows}")
            return affected_rows
        except Exception as e:
            print(f"执行更新SQL失败: {str(e)}")
            if self.conn:
                self.conn.rollback()
            raise
    
    def close(self):
        """
        关闭数据库连接和游标
        """
        if self.cursor:
            self.cursor.close()
            self.cursor = None
        if self.conn:
            self.conn.close()
            self.conn = None
        print("数据库连接已关闭")
    
    def __enter__(self):
        """支持上下文管理器"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器退出时关闭连接"""
        self.close()