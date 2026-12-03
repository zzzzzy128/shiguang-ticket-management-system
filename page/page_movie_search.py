
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from base.base import BasePage
from config import BASE_URL


class PageMovieSearch(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # 搜索框
        self.search_input = (By.XPATH, "//*[@id='searchMovie']")
        # 搜索成功结果：第一部电影名称
        self.success_result = (By.XPATH,"/html/body/div[2]/div/div[2]/div[2]/ul/li[1]/div[2]/a")
        # 搜索失败结果：电影搜索结果区域
        self.fail_result = (By.XPATH,"/html/body/div[2]/div/div[2]/div[2]")

    def open_url(self):
        """打开电影页面"""
        self.driver.get(BASE_URL + "/jsp/mainPage.jsp")

    def movie_search(self, movie_name):
        """搜索电影"""
        self.base_input(self.search_input, movie_name)
        self.fd_element(self.search_input).send_keys(Keys.ENTER)
        time.sleep(1)

    def get_success_result(self):
        """获取搜索成功结果"""
        return self.fd_element(self.success_result).text

    def get_fail_result(self):
        """获取搜索失败结果"""
        return self.fd_element(self.fail_result).text

