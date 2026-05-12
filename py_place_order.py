import http.client
import json


def place_sell_order(order_details, child_info, logging):
    try:
        payload = {
            "variety": order_details['variety'],
            "tradingsymbol": order_details['tradingsymbol'],
            "symboltoken": order_details['symboltoken'],
            "transactiontype": order_details['transactiontype'],
            "exchange": order_details['exchange'],
            "ordertype": "MARKET",
            "producttype": order_details["producttype"],
            "duration": order_details["duration"],
            "price": order_details["price"],
            "triggerprice": order_details["triggerprice"],
            "stoploss": order_details["stoploss"],
            "quantity": child_info['quantity']
        }
        headers = {
            'X-PrivateKey': child_info['api_key'],
            'X-ClientLocalIP': 'CLIENT_LOCAL_IP',
            'X-ClientPublicIP': 'CLIENT_PUBLIC_IP',
            'X-MACAddress': 'MAC_ADDRESS',
            'X-UserType': 'USER',
            'Authorization': child_info['authToken'],
            'Accept': 'application/json',
            'X-SourceID': 'WEB',
            'Content-Type': 'application/json'
        }
        payload_bytes = json.dumps(payload).encode('utf-8')
        conn = http.client.HTTPSConnection("apiconnect.angelone.in")
        conn.request("POST", "/rest/secure/angelbroking/order/v1/placeOrder", payload_bytes, headers)
        res = conn.getresponse()
        response_data = res.read()
        response_data_json = json.loads(response_data)
        logging.info(f"Order Status - {response_data_json}")
    except Exception as e:
        print(str(e))
        return {"message": "Something Went Wrong!", "rval": 0}




