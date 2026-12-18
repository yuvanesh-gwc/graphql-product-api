from strawberry.dataloader import DataLoader
from app.gql import data

async def _batch_categories(keys: list[int]):
    rows = {c["id"]: c for c in data.get_categories(keys)}
    return [rows.get(k) for k in keys]   # order = keys order (must)

def make_category_loader():
    return DataLoader(load_fn=_batch_categories)