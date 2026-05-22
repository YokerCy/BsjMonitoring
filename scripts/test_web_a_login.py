from common.get_driver_util import GetDriverUtil

from pages.login_page import LoginPage


class TestWebLogin:

    def setup_method(self):
        # 实例化一个驱动
        self.web_driver = GetDriverUtil.get_web_driver()
        # 实例化一个LoginPage的对象
        self.login_page = LoginPage(self.web_driver)
        # 将浏览器窗口调至最大
        self.web_driver.maximize_window()

    def test_web_login(self):
        # 调用登录方法
        # 正式环境
        # self.login_page.toggle_language()
        self.login_page.login("testU", "a123456")
