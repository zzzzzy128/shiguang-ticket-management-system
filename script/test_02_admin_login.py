import allure
import pytest
from script import log
from tools import read_json


@allure.feature("管理员登录")
class TestadminLogin:
    @allure.story("登录功能")
    @pytest.mark.parametrize("username,password,expect",read_json("admin_login.json"))
    def test_01_admin_login(self, a_login, username, password, expect):
        # 准备数据
        try:
            # 调用方法
            a_login.login(username, password)
            # 获取结果
            if expect == "正在热映":
                result = a_login.get_success_result()
            else:
                result = a_login.get_fail_result()
            # 打印日志
            log.info(f"登录结果:{result},期望值:{expect}")
            # 断言
            assert expect in result
        except Exception as e:
            log.error(f"测试执行过程中发生异常: {e}")
            raise



