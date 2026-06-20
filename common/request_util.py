import requests
def send_post(url,json_data=None,headers=None,timeout=5):
    try:
        resp = requests.post(url,json=json_data,headers=headers,timeout=timeout)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.Timeout:
        print(f"请求超时：{url}")
        return None
    except requests.exceptions.ConnectionError:
        print(f"无法连接服务器:{url}")
        return None
    except Exception as ex:
        print(f"POST请求失败:{str(ex)}")
        return None
def send_get(url,params=None,headers=None,timeout=5):
    try:
        resp = requests.get(url,params=params,headers=headers,timeout=timeout)
        resp.raise_for_status()
        return resp.json()
    except Exception as ex:
        print(f"GET请求失败:{str(ex)}")
        return None


