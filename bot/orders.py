from bot.client import BinanceTestnetClient
from bot.logging_config import logger
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> dict:
    """
    Validates input and places an order on the Binance Futures Testnet.
    """
    logger.info("--- Starting order placement process ---")
    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)
    except ValueError as e:
        logger.error(f"Validation Error: {e}")
        raise

    client = BinanceTestnetClient()
    
    endpoint = "/fapi/v1/order"
    
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }
    
    if order_type == "LIMIT":
        params["timeInForce"] = "GTC"
        params["price"] = price
        
    logger.info(f"Order validated. Submitting: {params}")
    
    return client._request("POST", endpoint, params)
