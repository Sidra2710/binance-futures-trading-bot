from bot.client import get_client
from bot.logging_config import logger
import time


def place_order(
    symbol,
    side,
    order_type,
    quantity,
    price=None
):
    client = get_client()

    try:

        logger.info(
            f"REQUEST: {symbol} {side} "
            f"{order_type} qty={quantity} "
            f"price={price}"
        )

        if order_type == "MARKET":

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            # Wait for Binance to process the order
            time.sleep(2)

            response = client.futures_get_order(
                symbol=symbol,
                orderId=response["orderId"]
            )

        else:

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logger.info(f"RESPONSE: {response}")

        return response

    except Exception as e:
        logger.error(str(e))
        raise