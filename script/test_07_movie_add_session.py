import allure
import pytest
from page.page_add_session import PageAddSession
from script import log
from tools import read_json

@allure.feature("管理员添加场次")
class TestAddSession:
    @allure.story("添加电影场次")
    @pytest.mark.parametrize("movie,cinema,hall,session_time,price,expect",read_json("add_session.json"))
    def test_add_session(self, admin_login_success, movie, cinema, hall,
                         session_time, price, expect):
        # 准备数据
        page_add_session = PageAddSession(admin_login_success.driver)
        try:
            # 调用方法
            page_add_session.add_session(movie, cinema, hall, session_time, price)
            # 获取结果
            if expect == "成功":
                result = page_add_session.get_success_result()
            else:
                result = page_add_session.get_fail_result()
            log.info(f"实际结果：{result} | 期望值：{expect}")
            # 断言
            assert expect in result
        except Exception as e:
            log.error(f"添加场次测试异常：{e}")
            raise