import pytest
from common.request_util import send_post
from config.config import BASE_URL
@pytest.mark.parametrize(
    "userId, goodsId, buyNum, expect_http_code, expect_success",
    [
        # 正向正常下单
        (1001, 1001, 1, 200, True),
        # 边界最小值1
        (1001, 1001, 1, 200, True),
        # 边界最大值9999（需提前保证库存充足）
        (1001, 1001, 9999, 400, False),
        # 异常：购买负数
        (1001, 1001, -5, 400, False),
        # 异常：不存在的商品ID
        (1001, 9999, 1, 400, False),
    ]
)
def test_create_order(get_token,db,test_goods,
                      userId, goodsId, buyNum, expect_http_code, expect_success):
    headers={
        "token":get_token,
    }
    req_body={
        "userId":userId,
        "goodsId":goodsId,
        "buyNum":buyNum,
        "price":99.0
    }
    url=f"{BASE_URL}/order/create"
    res_data=send_post(url,req_body,headers)
    assert res_data is not None,"接口请求无返回，网络异常"
    assert res_data["status_code"]==expect_http_code,f"预期状态码{expect_http_code},实际{res_data['status_code']}"
    if expect_success is True:
        order_sql = f"SELECT * FROM orders WHERE user_id={userId} ORDER BY create_time DESC LIMIT 1;"
        order_info = db.query_one(order_sql)
        # 断言订单参数和入参一致
        assert order_info["goods_id"] == goodsId
        assert order_info["buy_num"] == buyNum

        # 查询商品库存，校验扣减数量
        goods_sql = f"SELECT stock FROM goods WHERE goods_id={goodsId};"
        goods_info = db.query_one(goods_sql)
        assert goods_info["stock"] == 10 - buyNum
        print(f"【校验通过】订单入库、库存扣减正常")