from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

def get_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_SECRET_KEY")

    client = Client(api_key, api_secret)

    # Binance Futures Testnet endpoint
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    # Fix timestamp issue
    server_time = client.get_server_time()
    local_time = int(__import__("time").time() * 1000)
    client.timestamp_offset = server_time['serverTime'] - local_time

    return client