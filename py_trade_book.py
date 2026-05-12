import json
import http.client
import time

from pyotp import TOTP
from SmartApi import SmartConnect
from account_config import FOLLOWERS
from db_connection import py_connection


def login(api_key, client_id, pin, totp, quantity):
    obj = SmartConnect(api_key=api_key)
    data = obj.generateSession(client_id, pin, TOTP(totp).now())
    return obj, data, api_key, quantity, client_id


def store_trade_book_data():
    followers = [login(f["api_key"], f["client_id"], f["pin"], f["totp"], f['quantity']) for f in FOLLOWERS]
    for follower in followers:
        data = fetch_trade_book(follower[2], follower[1]['data']['jwtToken'])
        if data is not None:
            tradebook_log(data, follower)
    time.sleep(60)


def fetch_trade_book(api_key, authToken):
    headers = {
        'Authorization': authToken,
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'X-UserType': 'USER',
        'X-SourceID': 'WEB',
        'X-ClientLocalIP': 'CLIENT_LOCAL_IP',
        'X-ClientPublicIP': 'CLIENT_PUBLIC_IP',
        'X-MACAddress': 'MAC_ADDRESS',
        'X-PrivateKey': api_key
    }
    conn = http.client.HTTPSConnection("apiconnect.angelone.in")
    conn.request("GET", "/rest/secure/angelbroking/order/v1/getTradeBook", '', headers)
    res = conn.getresponse()
    response_data = res.read()
    response_data_json = json.loads(response_data)
    if response_data_json['message'] == 'SUCCESS':
        return response_data_json['data']
    return []


def tradebook_log(datas, follower):
    try:
        print(datas)
        # for data in datas:
        #     qry = "{call InsertIntoTradeBook (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)}"
        #     params = (data.get("exchange"),
        #     data.get("producttype"),
        #     data.get("tradingsymbol"),
        #     data.get("instrumenttype"),
        #     data.get("symbolgroup"),
        #     data.get("strikeprice"),
        #     data.get("optiontype"),
        #     data.get("expirydate"),
        #     data.get("marketlot"),
        #     data.get("precision_val"),
        #     data.get("multiplier"),
        #     data.get("tradevalue"),
        #     data.get("transactiontype"),
        #     data.get("fillprice"),
        #     data.get("fillsize"),
        #     data.get("orderid"),
        #     data.get("fillid"),
        #     data.get("filltime"),
        #     follower[4]
        #               )
        #     py_connection.call_prop(qry, params)
    except Exception as e:
        print(str(e))


print(store_trade_book_data())