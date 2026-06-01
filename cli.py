import argparse
import os
from dotenv import load_dotenv
from bot.client import BinanceClient
from bot.orders import place_order
from bot.validators import validate_inputs
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger("cli")

def print_summary(symbol, side, order_type, quantity, price=None):
    print("\n--- Order Request ---")
    print(f"  Symbol   : {symbol.upper()}")
    print(f"  Side     : {side.upper()}")
    print(f"  Type     : {order_type.upper()}")
    print(f"  Quantity : {quantity}")
    if price:
        print(f"  Price    : {price}")

def print_response(response: dict):
    print("\n--- Order Response ---")
    print(f"  Order ID  : {response.get('orderId')}")
    print(f"  Status    : {response.get('status')}")
    print(f"  Exec Qty  : {response.get('executedQty')}")
    print(f"  Avg Price : {response.get('avgPrice', 'N/A')}")
    print("\n✅ Order placed successfully!\n")

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Bot")
    parser.add_argument("--symbol",     required=True)
    parser.add_argument("--side",       required=True)
    parser.add_argument("--type",       required=True, dest="order_type")
    parser.add_argument("--quantity",   required=True)
    parser.add_argument("--price",      default=None)
    parser.add_argument("--stop-price", default=None)
    args = parser.parse_args()

    try:
        validate_inputs(args.symbol, args.side, args.order_type,
                        args.quantity, args.price)
    except ValueError as e:
        print(f"\n❌ Validation Error: {e}\n")
        return

    api_key    = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    base_url   = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")

    if not api_key or not api_secret:
        print("❌ Missing API keys in .env file")
        return

    client = BinanceClient(api_key, api_secret, base_url)
    print_summary(args.symbol, args.side, args.order_type, args.quantity, args.price)

    try:
        response = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=float(args.quantity),
            price=float(args.price) if args.price else None,
            stop_price=float(args.stop_price) if args.stop_price else None,
        )
        print_response(response)
    except Exception as e:
        print(f"\n❌ Order failed: {e}\n")
        logger.error(f"Order failed: {e}")

if __name__ == "__main__":
    main()