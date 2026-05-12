from SmartApi.smartConnect import SmartConnect
import time
from pyotp import TOTP
from py_place_order import place_sell_order
from account_config import FOLLOWERS
from concurrent.futures import ThreadPoolExecutor
import logging
import os
from datetime import datetime, time as dt_time

from py_trade_book import store_trade_book_data

# Setup logging folder and file
log_folder = "logs"
os.makedirs(log_folder, exist_ok=True)
date_str = datetime.now().strftime("%d-%m-%Y")
log_filename = f"log-{date_str}.log"
log_path = os.path.join(log_folder, log_filename)

logging.basicConfig(
    filename=log_path,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

# MASTER_API_KEY = "8mQf725u"
# MASTER_CLIENT_ID = "AAAI267465"
# MASTER_PIN = "0223"
# MASTER_TOTP = "KWPNAKRO34VBIQ6P3EPP3P3QA4"


MASTER_API_KEY = "2BRmUv5i"
MASTER_CLIENT_ID = "AAAC122484"
MASTER_PIN = "0852"
MASTER_TOTP = "SJN37U5NPWBELBTGZ76LFWXIOU"


mirrored_order_ids = set()
running = False


def login(api_key, client_id, pin, totp, quantity):
    obj = SmartConnect(api_key=api_key)
    data = obj.generateSession(client_id, pin, TOTP(totp).now())
    print(data)
    print("login success")
    logging.info(f"login success - {client_id}")
    return obj, data, api_key, quantity


def fetch_master_orders(master_obj):
    orders = master_obj.orderBook()
    return orders['data']


def place_order(follower_obj, order):
    print("Start Place Order", order)
    logging.info(f"Start Place Order - {order}")
    try:
        pass
        # data = {"api_key": follower_obj[2], "authToken": follower_obj[1]['data']['jwtToken'], "quantity": follower_obj[3]}
        # place_sell_order(order, data, logging)
    except Exception as e:
        logging.error(f"Order failed for follower: {str(e)}")


def is_trading_time():
    now = datetime.now().time()
    start_time = dt_time(8, 10)
    end_time = dt_time(23, 30)
    return start_time <= now <= end_time


def is_exact_time_3_45_pm():
    now = datetime.now().time()
    target_time = dt_time(15, 45)
    return now.hour == target_time.hour and now.minute == target_time.minute


def run_trading_bot():
    print("------------")
    global mirrored_order_ids, running
    # if running:
    #     logging.info("Trading bot already running")
    #     return
    # running = True
    # logging.info("Trading session started")

    # Login master and followers
    master, data, api_key, master_quantity = login(MASTER_API_KEY, MASTER_CLIENT_ID, MASTER_PIN, MASTER_TOTP, 0)
    print(api_key)
    print(data)
    followers = [login(f["api_key"], f["client_id"], f["pin"], f["totp"], f['quantity']) for f in FOLLOWERS]
    mirrored_order_ids = set()
    # while is_trading_time():
    #     try:
    #         master_orders = fetch_master_orders(master)
    #         print(master_orders)
    #         # logging.info("Fetched order book data")
    #         # if master_orders:
    #         #     for order in master_orders:
    #         #         if order["orderid"] not in mirrored_order_ids and order["status"] == "complete":
    #
    #         #             with ThreadPoolExecutor(max_workers=10) as executor:
    #         #                 futures = [executor.submit(place_order, follower, order) for follower in followers]
    #         #                 for future in futures:
    #         #                     future.result()
    #         #             mirrored_order_ids.add(order["orderid"])
    #     except Exception as e:
    #         logging.error(f"Error in trading loop: {str(e)}")
    #     time.sleep(10)

    logging.info("Trading session ended")
    running = False


# if __name__ == "__main__":
run_trading_bot()
    # while True:
    #     weekday = datetime.now().weekday()
    #     if weekday < 5 and is_trading_time():
    #         run_trading_bot()
    #     if weekday < 5 and is_exact_time_3_45_pm():
    #         store_trade_book_data()
    #     time.sleep(30)


