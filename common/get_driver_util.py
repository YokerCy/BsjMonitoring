from selenium import webdriver
# 获取web


class GetDriverUtil:
    web_driver = None

    @classmethod
    def get_web_driver(cls):
        if cls.web_driver is None:
            cls.web_driver = webdriver.Chrome()
            # 正式环境
            cls.web_driver.get("https://ytest.gpstracktech.com/#/loginv2")
            # 测试环境
            # cls.web_driver.get("https://login.27yn.cn/?service=https%3A%2F%2Fapp.27yn.cn&app=companyCenter")
        return cls.web_driver
