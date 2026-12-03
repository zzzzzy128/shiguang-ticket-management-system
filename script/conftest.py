
from selenium import webdriver
from page.page_movie_session import PageMovieSession
from page.page_user_login import PageuserLogin
from tools import read_json_dict
import allure
import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    # 测试用例执行失败时截图
    if report.when == "call" and report.failed:
        driver = None
        # 获取浏览器驱动
        for value in item.funcargs.values():
            if hasattr(value, "get_screenshot_as_png"):
                driver = value
                break
            if hasattr(value, "driver"):
                temp_driver = value.driver
                if temp_driver and hasattr(temp_driver, "get_screenshot_as_png"):
                    driver = temp_driver
                    break
        # 添加截图到 Allure 报告
        if driver:
            allure.attach(
                driver.get_screenshot_as_png(),
                name=f"{item.name}_失败截图",
                attachment_type=allure.attachment_type.PNG)
# 编写浏览器驱动创建退出
@pytest.fixture()
@allure.title("启动浏览器")
def browser():
    # 创建浏览器驱动对象
    driver = webdriver.Chrome()  # 打开Chrome浏览器
    # 浏览器最大化
    driver.maximize_window()
    driver.implicitly_wait(10)
    # 返回驱动对象
    yield driver
    driver.quit()

@pytest.fixture()
@allure.title("打开登录页面")
def a_login(browser):
    """登录页面对象"""
    page_user_login = PageuserLogin(browser)
    # 打开登录页面
    page_user_login.open_url()
    # 返回登录页面对象
    return page_user_login

@pytest.fixture()
@allure.title("用户登录成功")
def login_success(a_login):
    """登录成功"""
    a_login.login("111", "111")
    return a_login

@pytest.fixture()
@allure.title("管理员登录成功")
def admin_login_success(a_login):
    """登录成功"""
    a_login.login("admin", "123456")
    return a_login

@pytest.fixture()
@allure.title("选择电影及场次")
def movie_session(login_success):
    # 读取场次数据
    session_data = read_json_dict("movie_session.json")[0]
    # 创建页面对象
    page_movie_session = PageMovieSession(login_success.driver)
    # 选择电影场次
    page_movie_session.movie_session(
        session_data["movie"],
        session_data["first_date"],
        session_data["cinema"],
        session_data["seat_cinema"],
        session_data["second_date"],
        session_data["session_time"],
        session_data["hall"]
    )
    return page_movie_session
