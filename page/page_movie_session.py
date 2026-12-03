import time
from selenium.webdriver.common.by import By
from base.base import BasePage
class PageMovieSession(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # 第一轮日期列表
        self.first_date_list = (By.XPATH,"//*[contains(@class,'tags-date')]/*/*")
        self.success_result = (By.XPATH, "/html/body/div[3]/div[1]/div[2]/span[2]")
        self.fail_result = (By.XPATH, "/html/body/div[3]/div/div/div[3]/table/thead/tr/th[1]")
        self.fail_result_no_login = (By.XPATH, "//*[@id='layui-layer1']/div[2]")
        # 根据电影名称获取购票按钮
    def get_movie_button(self, movie):
        return self.fd_element((By.XPATH,
            f"//*[contains(@class,'movie-title-padding') and @title='{movie}']"
            f"/ancestor::li[1]"
            f"//*[contains(@class,'movie-detail')]//a"))
        # 点击购票按钮
    def click_movie_button(self, movie):
        self.get_movie_button(movie).click()
    # # 选择第一轮日期
    def select_first_date(self, index):
        self.base_switch_handle(self.first_date_list)
        dates = self.fd_elements(self.first_date_list)
        if index != "":
            dates[int(index)].click()
            time.sleep(1)
    # 根据影院名称获取影院
    def get_cinema(self, cinema):
        return self.fd_element((By.XPATH,
            f"//*[contains(@class,'tags-brand')]"
            f"//*[normalize-space()='{cinema}']"))#f"//*[contains(@class,'tags-brand')]/li/a[text()='{cinema}']"
    #点击影院
    def click_cinema(self, cinema):
        if cinema == "":
            return
        self.get_cinema(cinema).click()
        time.sleep(1)
    # 获取指定影院对应的选座购票按钮
    def get_cinema_seat_button(self, seat_cinema):
        return self.fd_element((By.XPATH,
        f"//*[@class='cinema-name' and text()='{seat_cinema}']/../following-sibling::div/a"))
    # 点击指定影院的选座购票按钮，影院为空时默认全部影院，不执行点击
    def click_cinema_seat_button(self, seat_cinema):
            self.get_cinema_seat_button(seat_cinema).click()
            time.sleep(1)
    # 获取第二轮日期
    def get_second_date(self, index):
        return self.fd_element((By.XPATH,f"//*[contains(@class,'show-date')]/*[@data-index='{index}']"))
    # 选择第二轮日期
    def select_second_date(self, index):
        # 空字符串代表默认今天，不需要点击
        if index != "":
            self.get_second_date(index).click()
            time.sleep(1)
   # 根据放映时间和影厅获取选座按钮
    def get_session_seat_button(self, session_time, hall):
        return self.fd_element((By.XPATH,
                                f"//*[contains(@class,'plist')]"
                                f"//*[contains(@class,'begin-time') and contains(.,'{session_time}')]"
                                f"/ancestor::tr[.//*[contains(@class,'hall') and text()='{hall}']]"
                                f"//*[contains(@class,'buy-btn')]"))
    # 点击指定场次的选座按钮
    def click_session_seat_button(self, session_time, hall):
        self.get_session_seat_button(session_time, hall).click()
        time.sleep(1)
    # 完整业务方法
    def movie_session(self, movie, first_date, cinema, seat_cinema,
                  second_date, session_time, hall):
        # 点击电影购票按钮
        self.click_movie_button(movie)
        # 选择第一轮日期（传入索引）
        self.select_first_date(first_date)
        # 选择第一轮影院
        self.click_cinema(cinema)
        # 点击指定影院的选座购票按钮
        self.click_cinema_seat_button(seat_cinema)
        # 选择第二轮日期（传入索引）
        self.select_second_date(second_date)
        # 点击指定时间和影厅的选座按钮
        self.click_session_seat_button(session_time, hall)
    # 获取成功结果
    def get_success_result(self):
        return self.fd_element(self.success_result).text
    # 获取失败结果
    def get_fail_result(self):
        return self.fd_element(self.fail_result).text
    def get_fail_result_no_login(self):
        return self.fd_element(self.fail_result_no_login).text
