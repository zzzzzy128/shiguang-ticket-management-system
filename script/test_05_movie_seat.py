import allure
import pytest
from page.page_movie_seat import PageMovieSeat
from script import log
from tools import read_json

@allure.feature("选座")
class TestMovieSeat:
    @allure.story("选择座位")
    @pytest.mark.parametrize("seats", read_json("movie_seat.json"))
    def test_movie_seat(self, movie_session, seats):
        # 准备数据
        page_movie_seat = PageMovieSeat(movie_session.driver)
        try:
            # 调用方法
            page_movie_seat.movie_seat(seats)
            # 获取结果
            for item in seats:
                row = item["row"]
                seat = item["seat"]
                expect = item["expect"]
                result = page_movie_seat.get_seat_status(row, seat)
                # 打印日志
                if expect == "selected":
                    log.info(f"第{row}排第{seat}个座位：选座成功,实际状态:{result}，期望状态:{expect}")
                else:
                    log.info(f"第{row}排第{seat}个座位：已售座位跳过成功,实际状态:{result}，期望状态:{expect}")
                # 断言
                assert expect in result
        except Exception as e:
            log.error(f"测试执行过程中发生异常: {e}")
            raise
    @allure.story("取消选择座位")
    @pytest.mark.parametrize("seats", read_json("movie_cancel_seat.json"))
    def test_movie_cancel_seat(self, movie_session, seats):
        # 准备数据
        page_movie_seat = PageMovieSeat(movie_session.driver)
        try:
            # 调用方法
            page_movie_seat.movie_seat_cancel(seats)
            # 获取结果
            for item in seats:
                row = item["row"]
                seat = item["seat"]
                expect = item["expect"]
                result = page_movie_seat.get_seat_status(row, seat)
                # 打印日志
                if expect == "selected":
                    log.info(f"第{row}排第{seat}个座位：取消选座成功,实际状态:{result}，期望状态:{expect}")
                else:
                    log.info(f"第{row}排第{seat}个座位：已售座位跳过成功,实际状态:{result}，期望状态:{expect}")
                # 断言
                assert expect in result
        except Exception as e:
            log.error(f"测试执行过程中发生异常: {e}")
            raise
