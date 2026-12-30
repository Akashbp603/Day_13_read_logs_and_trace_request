
import logging

from app import repository

log = logging.getLogger("shop.service")
UNIT_PRICE = 500


def create_order(email: str, quantity: int) -> dict:
    total = UNIT_PRICE * quantity
    log.info("calculated total quantity=%s total=%s", quantity, total)
    order_id = repository.insert_order(email, quantity, total)
    return repository.get_order(order_id)