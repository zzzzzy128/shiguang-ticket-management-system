import allure
import pytest
from page.page_movie_order import PageMovieOrder
from page.page_movie_seat import PageMovieSeat
from script import log
from tools import read_json


@allure.feature("下单")
class TestMovieOrder:
    @allure.story("提交订单")
    @pytest.mark.parametrize("seats,expect", read_json("movie_order.json"))
    def test_movie_order(self, movie_session, seats, expect):
        # 准备数据
        page_movie_seat = PageMovieSeat(movie_session.driver)
        page_movie_order = PageMovieOrder(movie_session.driver)
        try:
            # 调用方法
            page_movie_seat.movie_seat(seats)
            # 获取结果
            if expect == "购票成功":
                page_movie_order.movie_order()
                result = page_movie_order.get_success_result()
                log.info(f"购票结果:{result}，期望结果:{expect}")
            else:
                # 获取下单按钮状态
                result = page_movie_order.get_order_status()
                # 打印日志
                log.info(f"下单按钮状态:{result}，期望状态{expect}")
            # 断言
            assert expect in result
        except Exception as e:
            log.error(f"测试执行过程中发生异常: {e}")
            raise