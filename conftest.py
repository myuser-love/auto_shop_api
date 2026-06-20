import pytest
from common.request_util import send_post
from common.db_util import DBUtil
from config.config import BASE_URL,LOGIN_USER,LOGIN_PWD

@pytest.fixture(scope="session")
def get_token():
    login_url = f"{BASE_URL}/login"
    login_body={
        "username": LOGIN_USER,
        "password": LOGIN_PWD
    }
    send_post(login_url, login_body)
    token="shop_auto_token_0001"
    yield token
    print("所有订单自动化用例执行完毕")
@pytest.fixture(scope="session")
def db():
    db_obj = DBUtil()
    yield db_obj
    db_obj.close()
@pytest.fixture(scope="function")
def test_goods(db):
    insert_sql="INSERT INTO goods(goods_id,stock,price) VALUES({1001,10,99.0});)"
    db.execute(insert_sql)
    goods_id=1001
    yield goods_id
    del_sql="DELETE FROM goods WHERE goods_id = {1001};"
    db.execute(del_sql)