from base.base import BasePage
from selenium.webdriver.common.by import By

from script import log


class PageAddSession(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # 管理员管理
        self.manage_button = (By.XPATH, "/html/body/div[1]/div/div[2]/ul/li[4]/a")
        # 场次管理
        self.session_manage = (By.XPATH, "/html/body/div[2]/div/div[1]/a[5]")
        # 添加场次
        self.add_session_button = (By.XPATH, "/html/body/div[2]/div/div[2]/div/div[2]/div/div[1]/div[1]/div[1]/button")
        # 电影
        self.movie_select = (By.XPATH, "//*[@id='scheduleadd']/div[1]/div/div/div/input")
        # 影院
        self.cinema_select = (By.XPATH, "//*[@id='scheduleadd']/div[2]/div/div/div/input")
        # 放映厅
        self.hall_select = (By.XPATH, "//*[@id='scheduleadd']/div[3]/div/div/div/input")
        # 场次时间
        self.session_time = (By.XPATH, "//*[@id='schedule_startTime_Text']")
        self.blank_area = (By.XPATH, "//*[@id='scheduleadd']/h3")
        # 价格
        self.price = (By.XPATH, "//*[@id='schedule_price_Text']")
        # 确认添加
        self.confirm_button = (By.XPATH, "//*[@id='layui-layer1']/div[3]/a[1]")
        # 添加成功提示
        self.success_result = (By.XPATH, "//*[@id='layui-layer2']/div[2]")
        self.fail_result = (By.XPATH, "//*[@id='layui-layer2']/div[2]")
  # 动态选择下拉框选项
    def select_option(self, select_loc, value):
        if value:
            self.base_click(select_loc)
            option_loc = (By.XPATH, f"//*[@lay-value='{value}']")
            self.base_click(option_loc)
        # 选择电影
    def select_movie(self, movie):
        self.select_option(self.movie_select, movie)
        # 选择影院
    def select_cinema(self, cinema):
        self.select_option(self.cinema_select, cinema)
        # 选择放映厅
    def select_hall(self, hall):
        self.select_option(self.hall_select, hall)
        # 输入场次时间
    def input_session_time(self, session_time):
        if session_time:
            self.base_click(self.session_time)
            self.base_input(self.session_time, session_time)
            self.base_click(self.blank_area)
      # 输入价格
    def input_price(self, price):
        if price:
            self.base_input(self.price, price)
        # 点击确认添加
    def click_confirm(self):
        self.base_click(self.confirm_button)
    #完整业务
    def add_session(self, movie, cinema, hall, session_time, price):
        # 进入添加场次页面
        self.base_click(self.manage_button)
        self.base_click(self.session_manage)
        self.base_click(self.add_session_button)
        # 选择电影、影院、放映厅
        self.select_movie(movie)
        self.select_cinema(cinema)
        self.select_hall(hall)
        # 输入场次时间和价格
        self.input_session_time(session_time)
        self.input_price(price)
        # 确认添加
        self.click_confirm()
        # 获取添加成功提示

    def get_success_result(self):
        result = self.fd_element(self.success_result).get_attribute("textContent")
        return result.strip()
    # def get_success_result(self):
    #     return self.fd_element(self.success_result).text

    # 获取添加失败提示
    def get_fail_result(self):
        result = self.fd_element(self.success_result).get_attribute("textContent")
        return result.strip()




