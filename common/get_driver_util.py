from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


# 获取web
class GetDriverUtil:

    web_driver = None
    @classmethod
    def get_web_driver(cls):
        if cls.web_driver is None:
            # 如果使用webdriver-manerger 无法自动管理webdriver驱动,
            # service = Service(ChromeDriverManager().install())
            # cls.web_driver = webdriver.Chrome(service= service)

            # 如果使用webdriver-manerger 无法自动管理webdriver驱动,则将对于
            cls.web_driver = webdriver.Chrome()
            # 测试环境
            cls.web_driver.get("https://ytest.gpstracktech.com/#/loginv2")
        return cls.web_driver

