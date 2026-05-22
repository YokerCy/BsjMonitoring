from selenium import webdriver
from selenium.webdriver.chrome.options import Options

class BrowserEngine:
    def __init__(self, browser_name= 'chrome'):
        self.browser_name = browser_name

    def get_driver(self):
        if self.browser_name.lower() == 'chrome':
            return self._init_chrome()
        elif self.browser_name.lower() == 'firefox':
            return self._init_firefox()
        elif self.browser_name.lower() == 'chrome_headless':
            return self._init_chrome_headless()
        else:
            raise NameError(f"不支持的浏览器类型：{self.browser_name}")

    def _init_chrome(self):
        option = webdriver.ChromeOptions()
        # 屏蔽自动化受控提示及密码保存弹窗
        option.add_experimental_option("excludeSwitches",['enable-automation', 'load-extension'])
        prefs = {"credentials_enable_service": False , "profile.password_maneger_enable": False}
        option.add_experimental_option("prefs", prefs)

        driver = webdriver.Chrome(option= option)
        driver.maximize_window()
        return driver

    def _init_chrome_headless(self):
       chrome_options = Options()
       chrome_options.add_argument('--headless')
       chrome_options.add_argument('--disable-gpu')
       return webdriver.Chrome(chrome_options = chrome_options)

    def _init_firefox(self):
        return webdriver.Firefox()