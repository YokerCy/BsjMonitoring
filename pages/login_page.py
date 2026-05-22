
#登录页面类（LoginPage）实现
from selenium.webdriver.common.by import By
import pages
import time
from common.base_page import BasePage


class LoginPage(BasePage):

    # def click_language_button(self):
    #     #切换成中文
    #     self.click_language_button(pages.toggle_language_button)

    def click_login_box(self):
        # 点击登录按钮
        self.click(pages.open_login_box)

    def send_username(self, username):
        # 输入用户名
        self.send_keys(pages.login_user, username)

    def send_password(self, password):
        # 输入密码
        self.send_keys(pages.login_pwd, password)

    def click_sign_in_button(self):
        # 点击登录按钮
        self.click(pages.sign_in_button)
    # def enter_username(self, username):
    #     """输入用户名"""
    #     self.send_keys(self.USERNAME_INPUT, username)
    #
    # def enter_password(self, password):
    #     """输入密码"""
    #     self.send_keys(self.PASSWORD_INPUT, password)
    #
    # def click_login_button(self):
    #     """点击登录按钮"""
    #     self.click(self.LOGIN_BUTTON)

    # def toggle_language(self):
    #     """封装完整的切换成中文操作"""
    #     self.click_language_button()

    def login(self, username, password):
        """封装完整的登录操作"""
        self.click_login_box()
        self.send_username(username)
        self.send_password(password)
        self.click_sign_in_button()
    # def login(self, username, password):
    #     """封装完整的登录操作"""
    #     self.enter_username(username)
    #     self.enter_password(password)
    #     self.click_login_button()
    #
    # def get_error_message(self):
    #     """获取错误提示信息"""
    #     return self.get_text(self.ERROR_MESSAGE)
    #
    # def is_login_successful(self):
    #     """判断登录是否成功（通过欢迎语判断）"""
    #     return self.is_element_visible(self.WELCOME_TEXT)