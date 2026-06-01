from bot.logging_config import setup_logger

logger = setup_logger("validators")

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_MARKET"}

def validate_inputs(symbol, side, order_type, quantity, price=None):
    errors = []

    if not symbol.isalnum():
        errors.append("Symbol must be alphanumeric")
    if side.upper() not in VALID_SIDES:
        errors.append(f"Side must be BUY or SELL")
    if order_type.upper() not in VALID_ORDER_TYPES:
        errors.append(f"Order type must be MARKET, LIMIT, or STOP_MARKET")

    try:
        qty = float(quantity)
        if qty <= 0:
            errors.append("Quantity must be positive")
    except ValueError:
        errors.append("Quantity must be a number")

    if order_type.upper() == "LIMIT":
        if price is None:
            errors.append("Price is required for LIMIT orders")
        else:
            try:
                p = float(price)
                if p <= 0:
                    errors.append("Price must be positive")
            except ValueError:
                errors.append("Price must be a number")

    if errors:
        for e in errors:
            logger.warning(f"Validation error: {e}")
        raise ValueError("\n".join(errors))

    logger.info("Input validation passed")