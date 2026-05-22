from selenium.webdriver.common.by import By

# -----------------------------------------------------toggle_language用例元素定位------------------------------------------------------------------------------------------
#点击切换语言按钮
# toggle_language_button = (By.CSS_SELECTOR, "div.actions > div > span > div > div:first-child > span")



# -----------------------------------------------------test_web_a_login用例元素定位------------------------------------------------------------------------------------------
#打开登录窗口
# login_box = (By.CSS_SELECTOR, "#app > div > div > header > div > div > div.actions > button")
open_login_box = (By.XPATH, "//div[@id='app']//div[@class='actions']/button")
login_user = (By.XPATH, "//input[@placeholder='Please enter username']")
login_pwd = (By.XPATH, "//input[@placeholder='Please enter password']")
sign_in_button = (By.XPATH, "//form//button/span")

# 关闭引导页
close_guide_page=(By.XPATH, "//svg[@class='svg']")

# -----------------------------------------------------test_web_b_monitor用例元素定位------------------------------------------------------------------------------------------
#进入监控页面
click_monitor_model = (By.XPATH, "//label[text()='Monitor']")
#点击添加用户按钮
click_add_user = (By.XPATH, "//div[contains(@class,'footer')]")
#输入用户名
user_name_input = (By.XPATH, "//input[@placeholder='Please Enter User Name']")
#输入用户密码
user_password_input = (By.XPATH, "//input[@placeholder='Please Enter Password']")
#点击保存按钮
click_save_button = (By.CSS_SELECTOR, "footer > button:nth-child(2)")
# 悬停在用户名的元素上
hover_user_name_element = (By.XPATH, "//span[@class='node_label']")
# 点击修改按钮
hover_edit_user_botton = (By.CSS_SELECTOR, "div.baseTreeVWrapper > span > svg.svg")