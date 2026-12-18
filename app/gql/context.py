from app.gql.loaders import make_category_loader

async def get_context():
    return {"category_loader": make_category_loader()}