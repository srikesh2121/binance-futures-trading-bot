import os
import time

from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY").strip()
API_SECRET = os.getenv("BINANCE_API_SECRET").strip()

if not API_KEY or not API_SECRET:
    raise ValueError("API keys missing")

print("API KEY loaded successfully")
print("SECRET KEY loaded successfully")

client = Client(
    api_key=API_KEY,
    api_secret=API_SECRET
)

client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

# Time sync
server_time = client.get_server_time()
system_time = int(time.time() * 1000)

client.timestamp_offset = server_time["serverTime"] - system_time

print("Time synchronized with Binance server")

# Test authentication
try:
    balance = client.futures_account_balance()
    print("[SUCCESS] API Authentication Successful")

except Exception as e:
    print("[ERROR] Authentication Failed")
    print(e)