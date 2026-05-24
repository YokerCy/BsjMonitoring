from time import sleep

import pages

from common.base_page import BasePage

class MonitorDriverManagement(BasePage):

    #点击新建设备按钮
    def click_add_driver(self):
        self.click(pages.click_add_driver)

    #点击输入设备名称
    def input_diver_name(self,driver_name):
        self.send_keys(pages.dirver_name_input, driver_name)

    #点击输入设备id
    def input_diver_id(self,device_id):
        self.send_keys(pages.dirver_device_id_input,device_id)

    #点击组织
    def select_group(self):
        self.click(pages.click_select_group)
        self.click(pages.click_group)

    def click_save_drive_button(self):
        self.click(pages.click_save_drive_button)

    # 添加设备
    def create_driver(self,driver_name, device_id):
        sleep(3)
        self.click_add_driver()
        self.input_diver_name(driver_name)
        self.input_diver_id(device_id)
        self.select_group()
        self.click_save_drive_button()

