from time import sleep

import pages


from common.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains
from common.get_driver_util import GetDriverUtil

class MonitorUserManagement(BasePage):


    # 点击添加用户按钮
    def click_add_user(self):
        self.click(pages.click_add_user)

    # 输入用户名
    def input_user_name(self, test_user_name):
        self.send_keys(pages.user_name_input, test_user_name)

    # 输入用户密码
    def input_user_password(self, test_user_password):
        self.send_keys(pages.user_password_input, test_user_password)

    #点击保存
    def click_save_button(self):
        self.click(pages.click_save_button)

    #鼠标悬停点击修改按钮
    def hover_user_name_element(self):
        self.hover_and_click(pages.hover_user_name_element, pages.hover_edit_user_botton, 60)

    # 创建用户
    def create_user(self, test_user_name, test_user_password):
        sleep(2)
        self.click_add_user()
        self.input_user_name(test_user_name)
        self.input_user_password(test_user_password)
        self.click_save_button()

    # 修改用户信息
    def edit_user_message(self):
        self.hover_user_name_element()
