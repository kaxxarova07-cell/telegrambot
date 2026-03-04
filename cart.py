from typing import Dict, List, Optional

# In-memory cart per user ID
# Store as dictionary: {"id": "iphone", "color": "Blue Titanium"}
CARTS: Dict[int, List[dict]] = {}

def get_cart(user_id: int) -> List[dict]:
    if user_id not in CARTS:
        CARTS[user_id] = []
    return CARTS[user_id]

def add_to_cart(user_id: int, product_id: str, color: Optional[str] = None) -> None:
    cart = get_cart(user_id)
    cart.append({"id": product_id, "color": color})

def clear_cart(user_id: int) -> None:
    if user_id in CARTS:
        CARTS[user_id] = []

def get_cart_total(user_id: int, catalog: Dict[str, dict]) -> int:
    cart = get_cart(user_id)
    total = 0
    for item in cart:
        product_id = item["id"]
        if product_id in catalog:
            total += catalog[product_id]['price']
    return total
