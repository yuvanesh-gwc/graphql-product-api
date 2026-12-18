PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 55000.0, "category_id": 1},
    {"id": 2, "name": "Mouse", "price": 500.0, "category_id": 2},
    {"id": 3, "name": "Keyboard", "price": 1500.0, "category_id": 2},
]
CATEGORIES = {1: {"id": 1, "name": "Computers"}, 2: {"id": 2, "name": "Accessories"}}

calls = {"category": 0}  # N+1 prove panna counter

def get_products():
    return PRODUCTS

def get_product(pid: int):
    return next((p for p in PRODUCTS if p["id"] == pid), None)

def create_product(name: str, price: float, category_id: int):
    p = {"id": len(PRODUCTS) + 1, "name": name, "price": price, "category_id": category_id}
    PRODUCTS.append(p)
    return p

def get_categories(ids: list[int]):
    calls["category"] += 1          # 1 batch = 1 call
    return [CATEGORIES[i] for i in ids if i in CATEGORIES]