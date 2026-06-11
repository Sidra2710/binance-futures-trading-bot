from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("BINANCE_API_KEY")
secret_key = os.getenv("BINANCE_SECRET_KEY")

try:
    client = Client(
        api_key,
        secret_key,
        {"timeout": 30}
    )

    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    balance = client.futures_account_balance()

    print("✅ Connected Successfully!")
    print(balance)

except Exception as e:
    print("❌ Connection Failed")
    print(type(e).__name__)
    print(e)