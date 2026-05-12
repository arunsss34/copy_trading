import json
import http.client


def fetch_order_book(api_key, authToken):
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
    conn.request("GET", "/rest/secure/angelbroking/order/v1/getOrderBook", '', headers)
    res = conn.getresponse()
    response_data = res.read()
    response_data_json = json.loads(response_data)
    return response_data_json


