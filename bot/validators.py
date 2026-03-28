from typing import Optional

def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper()
    if not symbol.endswith("USDT"):
        raise ValueError("Only USDT-M futures pairs are supported (e.g., BTCUSDT).")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    valid_types = ("MARKET", "LIMIT")
    if order_type not in valid_types:
        raise ValueError(f"Order type must be one of {valid_types}.")
    return order_type

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return quantity

def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    if order_type == "LIMIT" and price is None:
        raise ValueError("Price is required for LIMIT orders.")
    if price is not None and price <= 0:
        raise ValueError("Price must be greater than 0.")
    return price
