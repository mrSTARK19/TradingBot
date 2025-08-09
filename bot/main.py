# main.py

import logging
from base.basic_bot import BasicBot
from base.config import API_KEY, API_SECRET

# Logging setup
logging.basicConfig(
    filename="logs/bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    print("=== Simplified Binance Futures Trading Bot ===")

    # Get user inputs interactively
    order_type = input("Enter order type (market/limit): ").strip().lower()
    while order_type not in ["market", "limit"]:
        order_type = input("Invalid input. Enter 'market' or 'limit': ").strip().lower()

    symbol = input("Enter trading pair symbol (e.g., BTCUSDT): ").strip().upper()
    side = input("Enter order side (BUY/SELL): ").strip().upper()
    while side not in ["BUY", "SELL"]:
        side = input("Invalid input. Enter 'BUY' or 'SELL': ").strip().upper()

    quantity = float(input("Enter quantity: "))

    price = None
    if order_type == "limit":
        price = float(input("Enter price: "))

    # Initialize bot
    bot = BasicBot(API_KEY, API_SECRET, testnet=True)

    # Place order
    if order_type == "market":
        result = bot.place_market_order(symbol, side, quantity)
    else:
        result = bot.place_limit_order(symbol, side, quantity, price)

    # Output result
    print("\n===== ORDER RESULT =====")
    print(result)
    print("========================\n")

if __name__ == "__main__":
    main()
