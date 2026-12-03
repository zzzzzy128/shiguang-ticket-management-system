from selenium.webdriver.common.by import By

from base.base import BasePage
from script import log


class PageMovieSeat(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

     # 获取指定座位的定位信息
    def get_seat_loc(self, row, seat):
        return (By.XPATH, f"//*[@onclick='buySeat({row - 1},{seat - 1})']")
     # 获取指定座位的状态
    def get_seat_status(self, row, seat):
        return self.fd_element(self.get_seat_loc(row, seat)).get_attribute("class")
    # 选座
    def select_seat(self, seats):
        for item in seats:
            row = item["row"]
            seat = item["seat"]
            status = self.get_seat_status(row, seat)
            if "selectable" in status:
                self.base_click(self.get_seat_loc(row, seat))
            #     print(f"第{row}排第{seat}个座位：选座成功")
            # else:
            #     print(f"第{row}排第{seat}个座位：当前状态为{status}，跳过,选座失败")
        # 取消选座
    def cancel_seat(self, seats):
        for item in seats:
            row = item["row"]
            seat = item["seat"]
            status = self.get_seat_status(row, seat)
            if "selected" in status:
                self.base_click(self.get_seat_loc(row, seat))
            #     print(f"第{row}排第{seat}个座位：取消成功")
            # else:
            #     print(f"第{row}排第{seat}个座位：当前状态为{status}，跳过,取消选座失败")

    # 完整选座业务
    def movie_seat(self, seats):
        self.select_seat(seats)
    # 取消选座业务
    def movie_seat_cancel(self, seats):
        self.select_seat(seats)
        self.cancel_seat(seats)







