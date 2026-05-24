from common.get_driver_util import GetDriverUtil
from pages.monitor_diver_management import MonitorDriverManagement
from pages.monitor_user_management import MonitorUserManagement
from common.random_eleven_phone_num import randomElevenPhoneNum

class TestMonitorUserManagement:


    def setup_method(self):
        # 实例化一个驱动
        self.web_driver = GetDriverUtil.get_web_driver()
        #实例化一个MonitorUserManagement管理
        self.MonitorUserManagement= MonitorUserManagement(self.web_driver)


    def test_web_b_monitor_user_management(self):
        # 用户手机号码
        global_phone_number = randomElevenPhoneNum.generate_phone_number()
        # 调用创建用户方法
        self.MonitorUserManagement.create_user(global_phone_number, "a123456")
        print("用户成功创建")
        # 编辑用户信息 暂时跳过
        # self.MonitorUserManagement.edit_user_message()

