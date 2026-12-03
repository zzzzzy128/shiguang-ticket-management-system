from selenium.webdriver.common.by import By

from base.base import BasePage


class PageMovieOrder(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver)
        self.order_button = (By.XPATH, "/html/body/div[3]/div[2]/div[2]/div[4]/div[2]")
        self.pay_button=(By.XPATH,"/html/body/div[3]/div[3]/div[2]/div")
        self.success_result=(By.XPATH,"//*[@id='layui-layer1']/div[2]")
    #获取下单按钮状态
    def get_order_status(self):
        return self.fd_element(self.order_button).get_attribute("class")
    # 点击下单
    def click_order(self):
        self.base_click(self.order_button)
    # 点击确认支付
    def click_pay(self):
        self.base_click(self.pay_button)
    # 获取购票成功结果
    def get_success_result(self):
        return self.fd_element(self.success_result).text
    # 完整下单业务
    def movie_order(self):
        self.click_order()
        self.click_pay()