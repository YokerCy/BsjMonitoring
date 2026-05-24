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

# -----------------------------------------------------test_web_b_monitor_user_management用例元素定位------------------------------------------------------------------------------------------
#进入监控页面
click_monitor_model = (By.XPATH, "//label[text()='Monitor']")
#点击添加用户按钮
click_add_user = (By.CSS_SELECTOR, "div.aside_content > div.footer >span.svgIcon")
#输入用户名
user_name_input = (By.XPATH, "//input[@placeholder='Please Enter User Name']")
#输入用户密码
user_password_input = (By.XPATH, "//input[@placeholder='Please Enter Password']")
#点击保存按钮
click_save_button = (By.CSS_SELECTOR, "footer > button:nth-child(2)")
# 悬停在用户名的元素上
hover_user_name_element = (By.XPATH, "//span[@class='custom_tree_node']")
# 点击修改按钮
hover_edit_user_botton = (By.XPATH, "//svg[@class='svg']")

# -----------------------------------------------------test_web_b_monitor_driver_management用例元素定位------------------------------------------------------------------------------------------
#点击新建设备按钮
click_add_driver = (By.XPATH, "//div[@class='header space_between']/span")
#输入设备名称
dirver_name_input = (By.CSS_SELECTOR, "[placeholder='Please Enter Name']")
#输入设备id
dirver_device_id_input = (By.CSS_SELECTOR, "[placeholder='Please Enter Device ID']")
#点击组织选项
click_select_group = (By.XPATH, "//span[contains(text(), 'Please Select Group')]")
#选择默认组织
click_group = (By.XPATH, "//span[contains(text(), 'DEFAULT_GROUP')]")
#点击保存设备按钮
click_save_drive_button = (By.XPATH, "/html/body/div[5]/div/div/div/div/div[2]/button[2]")
