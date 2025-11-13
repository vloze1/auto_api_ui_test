import yaml
import os

# 配置文件路径
CONFIG_FILE_PATH = os.path.join(os.path.dirname(__file__), 'config.yaml')

# 加载配置文件
def load_config():
    """加载配置文件"""
    with open(CONFIG_FILE_PATH, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

# 获取当前激活的环境配置
def get_active_env_config():
    """获取当前激活的环境配置"""
    config = load_config()
    active_env = config.get('active_env', 'dev')
    return config['environments'][active_env]

# 获取基础URL
def get_base_url():
    """获取基础URL"""
    return get_active_env_config().get('base_url', '')

# 获取数据库配置
def get_db_config():
    """获取数据库配置"""
    return get_active_env_config().get('db', {})