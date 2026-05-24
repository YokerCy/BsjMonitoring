from typing import Self

from common.get_driver_util import GetDriverUtil
from pages.monitor_diver_management import MonitorDriverManagement
from pages.jump_to_navigation_bar import JumpToNavigationBar
from common.random_eleven_phone_num import randomElevenPhoneNum

class TestMonitorUserManagement:
    def setup_method(self):
        # 实例化一个驱动
        self.web_driver = GetDriverUtil.get_web_driver()
        # 实例化一个MonitorUserManagement接口
        self.MonitorDriverManagement = MonitorDriverManagement(self.web_driver)
        # 实例化一个MonitorUserManagement接口
        self.JumpToNavigationBar = JumpToNavigationBar(self.web_driver)

    def test_web_b_monitor_driver_management(self):
        # 用户手机号码
        global_phone_number = randomElevenPhoneNum.generate_phone_number()

        #调用跳转到监控管理页面方法
        self.JumpToNavigationBar.jump_to_navigation_bar()
        # 调用创建设备的方法
        self.MonitorDriverManagement.create_driver(global_phone_number,global_phone_number)
