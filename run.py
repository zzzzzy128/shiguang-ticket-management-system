import os
import pytest

if __name__ == "__main__":
    pytest.main(["-vs","./script/test_01_user_login.py","--alluredir","./report/json_report","--clean-alluredir"])
    os.system("allure generate ./report/json_report -o ./report/html_report --clean")