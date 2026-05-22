from common.get_driver_util import GetDriverUtil

from pages.monitor_user_management import MonitorUserManagement


class TestMonitorUserManagement:


    def setup_method(self):
        # 实例化一个驱动
        self.web_driver = GetDriverUtil.get_web_driver()
        #实例化一个MonitorUserManagement管理
        self. MonitorUserManagement= MonitorUserManagement(self.web_driver)

    def test_web_b_monitor_user_management(self):
        # 调用创建用户方法
        self.MonitorUserManagement.create_user("159000001118", "a123456")
        # 编辑用户信息
        self.MonitorUserManagement.edit_user_message()