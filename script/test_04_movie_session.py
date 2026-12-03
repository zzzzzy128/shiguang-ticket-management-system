import allure
import pytest
from page.page_movie_session import PageMovieSession
from script import log
from tools import read_json

@allure.feature("影院场次")
class TestMovieSession:
    @allure.story("登录后选择影院和场次")
    @pytest.mark.parametrize(
        "movie,first_date,cinema,seat_cinema,second_date,session_time,hall,expect",read_json("movie_session.json"))
    def test_01_movie_session(self, login_success, movie, first_date, cinema,
                              seat_cinema, second_date, session_time, hall, expect):
        try:
            # 创建页面对象
            page_movie_session = PageMovieSession(login_success.driver)
            # 调用方法
            page_movie_session.movie_session(movie, first_date, cinema, seat_cinema,second_date, session_time, hall)
            # 获取结果
            if expect == "选择座位":
                result = page_movie_session.get_success_result()
            else:
                result = page_movie_session.get_fail_result()
            log.info(f"选择场次结果：{result} | 期望值：{expect}")
            # 断言
            assert expect in result
        except Exception as e:
            log.error(f"选择电影场次失败：{e}")
            raise

    @allure.story("未登录选择影院和场次")
    @pytest.mark.parametrize("movie,first_date,cinema,seat_cinema,second_date,session_time,hall",
        [data[:7] for data in read_json("movie_session.json")])
    def test_02_movie_session_no_login(self, a_login, movie, first_date, cinema,
                                       seat_cinema, second_date, session_time, hall):
        try:
            # 创建页面对象
            page_movie_session = PageMovieSession(a_login.driver)
            # 调用方法
            page_movie_session.movie_session(movie, first_date, cinema, seat_cinema,second_date, session_time, hall)
            # 获取结果
            result = page_movie_session.get_fail_result_no_login()
            log.info(f"未登录选择场次结果：{result} | 期望值：未登录")
            # 断言
            assert "未登录" in result
        except Exception as e:
            log.error(f"未登录选择场次失败：{e}")
            raise