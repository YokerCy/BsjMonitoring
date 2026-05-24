import pages

from common.base_page import BasePage

# 跳转导航栏接口
class JumpToNavigationBar(BasePage):

    # 点击监控模块
    def click_monitor_model(self):
        self.click(pages.click_monitor_model)

    #跳转到监控导航栏方法
    def jump_to_navigation_bar(self):
        self.click_monitor_model()