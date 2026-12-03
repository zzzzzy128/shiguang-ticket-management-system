import pytest

from page.page_movie_session_ZD import PageMovieSessionZD
from script import log
from tools import read_json

class TestMovieSession:
    @pytest.mark.parametrize("expect",read_json("movie_session_ZD.json"))
    def test_01_movie_session(self, login_success, expect):

        try:
            # 创建页面对象
            page_movie_session = PageMovieSessionZD(login_success.driver)
            # 调用方法
            page_movie_session.movie_session()
            # 获取结果
            if expect == "选择座位":
                result = page_movie_session.get_success_result()
            else:
                result = page_movie_session.get_fail_result()
            log.info(f"搜索结果：{result} | 期望值：{expect}")
            #断言
            assert expect in result
        except Exception as e:
            log.error(f"所有日期都没有可购票场次：{e}")
            raise

    # @pytest.mark.parametrize("expect", read_json("movie_session_ZD.json"))
    def test_02_movie_session_no_login(self, a_login,expect="选择座位"):

        try:
            # 创建页面对象
            page_movie_session = PageMovieSessionZD(a_login.driver)
            # 调用方法
            page_movie_session.movie_session()
            # 获取结果
            if expect == "选择座位":
                result = page_movie_session.get_success_result()
            else:
                result = page_movie_session.get_fail_result()
            log.info(f"搜索结果：{result} | 期望值：{expect}")
            # 断言
            assert expect in result
        except Exception as e:
            log.error(f"所有日期都没有可购票场次：{e}")
            raise

