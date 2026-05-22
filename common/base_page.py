import logging
import os.path
import webdriver_manager.drivers.chrome
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time
import logging
from utils.driver_factory import BrowserEngine
from utils.configparser import localReadConfig
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class BasePage(object):
    def __init__(self, driver, base_url="", pagetitle=""):
        self.driver = driver
        self.base_url = base_url
        self.pagetitle = pagetitle

        # 如果未传入driver，则根据配置文件自动初始化
        if driver is None:
            browser_name= localReadConfig.get_browser("browser_name")
            engine = BrowserEngine(browser_name)
            self.driver = engine.get_driver()
        else:
            self.driver = driver
        #从配置文件中凭借基础URL
        scheme = localReadConfig.get_http("scheme")
        baseurl = localReadConfig.get_http("baseurl")
        port = localReadConfig.get_http("port")
        #端口访问
        #self.base_url = f"{scheme}://{baseurl}:{port}"
        #网址访问
        self.base_url = f"{scheme}://{baseurl}"
        self.timeout = 12
        self.wait = WebDriverWait(self.driver, self.timeout)
        self.action = ActionChains(driver)

        def open(self, url_suffix= ""):
            """打开指定URL，默认访问配置文件中的基础URL"""
            self.driver.get(self.base_url + url_suffix)

    def open(self):
        """打开页面，并校验页面链接是否加载正确"""
        self.driver.get(self.base_url)
        self.driver.maximize_window()
        # 可选：校验打开的窗口title是否与配置的title一致
        assert  self.on_page(self.pagetitle), f"打开页面失败{self.base_url}"

    def on_page(self, pagetitle):
        """通过title断言进入的页面是否正确"""
        return pagetitle in self.driver.title

    def forward(self):
        """浏览器前进"""
        self.driver.forward()
        logging.info("Click forward on current page.")

    def back(self):
        """浏览器后退"""
        self.driver.back()
        logging.info("Click back on current page.")

    def quit_browser(self):
        """退出浏览器"""
        self.driver.quit()

    def find_element(self, locator, timeout=10, poll_frequency=0.5):
        """
        重写元素定位方法，融入显式等待
        :param locator: 元组类型的定位器，如
        :param timeout: 最长等待时间
        :param poll_frequency: 轮询频率
        :return: 元素对象
        """
        try:
            logging.info(f"正在定位元素：定位方式->{locator[0]},元素值->{locator[1]}")
            element = WebDriverWait(self.driver, timeout, poll_frequency).until(
                EC.presence_of_element_located(locator)
        )
            return element
        except Exception as e:
            logging.error(f"定位元素集合失败: {locator}")
            raise e

    def send_keys(self, locator, text, clear_first=True, click_first=False):
        """
            封装输入操作
            :param locator: 定位器
            :param text: 要输入的文本
            :param clear_first: 输入前是否先清空
            :param click_first: 输入前是否先点击（某些日期控件需要先点击激活）
        """
        element = self.find_element(locator)
        if click_first:
            element.click()
        if clear_first:
            element.clear()
        element.send_keys(text)
        logging.info(f"向元素{locator} 输入了文本： {text}")

    def click(self, locator):
        """封装点击操作"""
        # 推荐等待元素可点击再执行点击，比仅仅存在更稳定
        try:
            element = WebDriverWait(self.driver,10).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            logging.info(f"点击了元素：{locator}")
        except Exception as e:
            logging.error(f"点击元素失败：{locator}")
            # 如果常规点击被遮挡，可以降级尝试JS点击
            self.click_by_js(locator)

    def clear(self, locator):
        """清空输入框"""
        element = self.find_element(locator)
        element.clear()

    def click_by_js(self, locator):
        """通过JavaScript执行点击，解决元素被遮挡无法点击的问题"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
        logging.info(f"通过JS点击了元素：{locator}")

    def scroll_to_element(self, locator):
        """拖动滚动条到指定元素位置"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoview()", element)

    def switch_frame(self, locator):
        """切换并等待frame加载"""
        try:
            WebDriverWait(self.driver, 10).until(
                EC.frame_to_be_available_and_switch_to_it((locator))
            )
            logging.info(f"成功切入 iframe:{locator}")
        except Exception as e:
            logging.error(f"切入 iframe 失败：{locator}")
            raise e

    def check_box(self, locator, select=True):
        """
        封装复选框操作
        :param select: True表示勾选，False表示取消勾选
        """
        element = self.find_element(locator)
        flag = element.is_selected()
        if select:
            if not flag:
                element.click()
        else:
            if flag:
                element.click()

    def get_windows_img(self):
        """保存图片到项目根目录的 /screenshots/ 下"""
        file_path = os.path.dirname(os.path.abspath('../utils')) + '/screenshots'
        rq = time.strftime('%Y%m%d%H%M', time.localtime(time.time()))
        screen_name = file_path + rq +'.png'
        try:
            self.driver.get_screenshot_as_file(screen_name)
            logging.info(f'已截图保存至：/screenshots/{rq}.png')
        except NameError as e:
            logging.error(f"截图失败！{e}")


        """鼠标操作公共方法类"""
    def hover_and_wait(self, hover_locator, target_locator, timeout=10):
        """
        悬停到指定元素并等待目标元素出现
        :param hover_locator: 需要悬停的元素定位器（元组形式，如 (By.XPATH, "//span[text()='设置']")）
        :param target_locator: 悬停后需要等待的目标元素定位器
        :param timeout: 等待超时时间（秒）
        :return: 目标元素WebElement对象
        """
        try:
            # 1. 定位需要悬停的元素
            hover_element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(hover_locator)
            )

            # 2. 执行鼠标悬停操作
            self.action.move_to_element(hover_element).perform()

            # 3. 等待目标元素可见
            target_element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(target_locator)
            )

            return target_element

        except TimeoutException:
            print(f"超时：悬停元素或目标元素在 {timeout} 秒内未出现")
            raise
        except Exception as e:
            print(f"悬停操作失败：{e}")
            raise

    def hover(self, locator, timeout=10):
        """
        简单的悬停操作
        :param locator: 元素定位器
        """
        element = WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
        self.action.move_to_element(element).perform()
        return self  # 支持链式调用

    def hover_and_click(self, hover_locator, click_locator, timeout=10):
        """
        悬停后点击目标元素
        """
        target = self.hover_and_wait(hover_locator, click_locator, timeout)
        target.click()
        return self

    def hover_and_get_text(self, hover_locator, target_locator, timeout=10):
        """
        悬停后获取目标元素的文本
        """
        target = self.hover_and_wait(hover_locator, target_locator, timeout)
        return target.text

    def multi_level_hover(self, locators, final_click=False):
        """
        多级菜单悬停（如一级菜单 -> 二级菜单 -> 三级菜单）
        :param locators: 定位器列表，按顺序排列
        :param final_click: 是否在最后一级点击
        """
        for i, locator in enumerate(locators):
            element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(locator)
            )
            self.action.move_to_element(element).perform()

            # 如果是最后一级且需要点击
            if i == len(locators) - 1 and final_click:
                element.click()