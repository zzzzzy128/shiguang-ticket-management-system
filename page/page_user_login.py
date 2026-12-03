# 类三要素
# 1.定义页面类
# 2.设置实例属性
# 3.定义实例方法
import time

from selenium.webdriver.common.by import By

from base.base import BasePage
from config import BASE_URL
from tools import DriverTools

class PageuserLogin(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.hover=(By.CLASS_NAME, "layui-nav-img")
        self.hover2=(By.XPATH, "/html/body/div[1]/div/ul/li/dl/dd/a")
        self.username=(By.ID, "UserName")
        self.password = (By.XPATH, "//*[@id='PassWord']")
        self.login_button = (By.XPATH, "/html/body/div[2]/div/div[1]/div[4]/input")
        self.success_result = (By.XPATH,"/html/body/div[2]/div/div[3]/div[1]/span[2]/span")
        self.fail_result = (By.XPATH,"/html/body/div[2]/div/div[1]/div[3]/label")

    def open_url(self):
        """打开网页"""
        self.driver.get(BASE_URL + "/jsp/mainPage.jsp")
    def login(self,username,password):
        self.base_hover_and_click(self.hover,self.hover2)
        self.base_input(self.username, username)
        self.base_input(self.password, password)
        self.base_click(self.login_button)
        time.sleep(2)

    def get_success_result(self):
        """获取成功结果"""
        return self.fd_element(self.success_result).text

    def get_fail_result(self):
        """获取失败结果"""
        return self.fd_element(self.fail_result).text

if __name__ == '__main__':
    # 创建对象
    lg = PageuserLogin(DriverTools.get_driver())
    # 打开页面
    lg.open_url()
    # 操作登录
    lg.login("test","123456")
