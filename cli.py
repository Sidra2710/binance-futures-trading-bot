import argparse

from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True
    )

    parser.add_argument(
        "--side",
        required=True
    )

    parser.add_argument(
        "--type",
        required=True
    )

    parser.add_argument(
        "--quantity",
        required=True
    )

    parser.add_argument(
        "--price"
    )

    args = parser.parse_args()

    try:

        symbol = args.symbol.upper()

        side = validate_side(args.side)

        order_type = validate_order_type(
            args.type
        )

        quantity = validate_quantity(
            args.quantity
        )

        if (
            order_type == "LIMIT"
            and not args.price
        ):
            raise ValueError(
                "Price required for LIMIT orders"
            )

        print("\n===== ORDER REQUEST =====")

        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")

        if args.price:
            print(f"Price: {args.price}")

        response = place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=args.price
        )

        print("\n===== ORDER RESPONSE =====")

        print(
            f"Order ID: "
            f"{response.get('orderId')}"
        )

        print(
            f"Status: "
            f"{response.get('status')}"
        )

        print(
            f"Executed Qty: "
            f"{response.get('executedQty')}"
        )

        # Show average price if available
        if response.get("avgPrice"):
            print(
                f"Average Price: "
                f"{response.get('avgPrice')}"
            )

        print(
            "\n✅ Order placed successfully"
        )

    except Exception as e:

        print(
            f"\n❌ Error: {str(e)}"
        )


if __name__ == "__main__":
    main()