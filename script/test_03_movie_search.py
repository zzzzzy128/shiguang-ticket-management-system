import allure
import pytest
from page.page_movie_search import PageMovieSearch
from script import log
from tools import read_json


@allure.feature("电影搜索")
class TestMovieSearch:
    @allure.story("搜索功能")
    @pytest.mark.parametrize("movie_name,expect", read_json("movie_search.json"))
    def test_movie_search(self, login_success, movie_name, expect):
        # 准备数据
        try:
            # 创建页面对象
            page_movie_search = PageMovieSearch(login_success.driver)
            # 调用方法
            page_movie_search.movie_search(movie_name)
            # 获取结果
            if expect == "":
                result = page_movie_search.get_fail_result()
            else:
                result = page_movie_search.get_success_result()
            # 打印日志
            log.info(f"搜索结果：{result} | 期望值：{expect}")
            # 断言
            assert expect in result
        except Exception as e:
            log.error(f"测试执行过程中发生异常：{e}")
            raise