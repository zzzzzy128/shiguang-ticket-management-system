
import time
from selenium.webdriver.common.by import By
from base.base import BasePage


class PageMovieSessionZD(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        # 电影
        self.movie = (By.XPATH, "/html/body/div[2]/div/div[3]/div[2]/ul/li[1]/div/div/a")
        # 第一轮日期
        self.date_first = (By.XPATH, "/html/body/div[4]/div/div[1]/ul/li[1]/ul/li[2]/a")
        # 影院选座按钮
        self.cinema_seat_button = (By.XPATH, "/html/body/div[4]/div/div[2]/div[1]/div[2]/a")
        # 第二轮日期
        self.date_second = (By.XPATH, "/html/body/div[3]/div/div/div[2]/span[2]")
        # 场次购票按钮
        self.buy_button = (By.XPATH, "/html/body/div[3]/div/div/div[3]/table/tbody/tr/td[5]/a")
        # 成功、失败结果
        self.success_result = (By.XPATH, "/html/body/div[3]/div[1]/div[2]/span[2]")
        self.fail_result = (By.XPATH, " //*[@id='layui-layer1']/div[2]")
    # 点击电影
    def click_movie(self):
        self.base_click(self.movie)
    # 第一轮日期判断：找到有影院的日期
    def select_first_date(self):
        # 切换到电影详情新标签页
        self.base_switch_handle(self.date_first)
        # 获取所有日期
        dates = self.driver.find_elements(*self.date_first)
        for date in dates:
            date.click()
            time.sleep(1)
            # 获取当前日期下的影院选座按钮
            cinemas = self.get_cinema_seat_button()
            if cinemas:
                return
        raise Exception("所有日期都没有可选影院")
    # 获取影院选座按钮
    def get_cinema_seat_button(self):
        return self.driver.find_elements(*self.cinema_seat_button)
    # 点击第一家影院的选座按钮
    def click_cinema_seat(self):
        self.get_cinema_seat_button()[0].click()
        time.sleep(1)
    # 第二轮日期判断：找到有场次的日期
    def select_second_date(self):
        # 获取影院下的所有日期
        dates = self.driver.find_elements(*self.date_second)
        for date in dates:
            date.click()
            time.sleep(1)
            # 获取当前日期下的购票按钮
            buttons = self.get_buy_buttons()
            if buttons:
                return
        raise Exception("所有日期都没有可购票场次")
    # 获取购票按钮
    def get_buy_buttons(self):
        return self.driver.find_elements(*self.buy_button)
    # 点击第一个购票按钮
    def click_buy_button(self):
        self.get_buy_buttons()[0].click()
        time.sleep(1)
    # 完整影院购票流程
    def movie_session(self):
        # 1. 点击电影，打开电影详情新标签页
        self.click_movie()
        # 2. 选择第一个有影院的日期
        self.select_first_date()
        # 3. 点击第一个影院的选座按钮
        self.click_cinema_seat()
        # 4. 选择第一个有场次的日期
        self.select_second_date()
        # 5. 点击第一个场次的购票按钮
        self.click_buy_button()
    # 获取成功结果
    def get_success_result(self):
        return self.fd_element(self.success_result).text
    # 获取失败结果
    def get_fail_result(self):
        return self.fd_element(self.fail_result).text

