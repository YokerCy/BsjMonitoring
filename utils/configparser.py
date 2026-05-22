import configparser
import os.path


class ReadConfig:
    def __init__(self):
        # 动态获取配置文件的绝对路径
        current_path = os.path.dirname(os.path.realpath(__file__))
        config_path = os.path.join(current_path, "config.ini")

        self.cf = configparser.ConfigParser()
        self.cf.read(config_path, encoding="utf-8")

    def get_http(self, name):
        """获取HTTP节下的配置值"""

    def get_browser(self, name):
        """获取Browser节下的配置值"""
        return  self.cf.get("Browser", name)
# 实例化供全局调用
localReadConfig = ReadConfig()