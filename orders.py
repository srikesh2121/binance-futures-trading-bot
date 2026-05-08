from binance.exceptions import BinanceAPIException

from bot.client import client
from bot.logging_config import setup_logger

logger = setup_logger()


def place_order(symbol, side, order_type, quantity, price=None):

    try:
        logger.info(
            f"Placing order: {symbol} {side} {order_type} "
            f"qty={quantity} price={price}"
        )

        # Create params dictionary
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        # Add LIMIT order fields
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        # Place order
        response = client.futures_create_order(
            **params,
            recvWindow=60000
        )

        logger.info(f"API Response: {response}")

        return response

    except BinanceAPIException as e:

        logger.error(f"Binance API Error: {e.message}")

        raise Exception(
            f"Binance Error [{e.code}]: {e.message}"
        )

    except Exception as e:

        logger.error(f"Unexpected Error: {str(e)}")

        raise Exception(str(e))