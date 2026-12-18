from typing import Optional
import strawberry
from app.gql import data

@strawberry.type
class Category:
    id: strawberry.ID
    name: str

@strawberry.type
class Product:
    id: strawberry.ID
    name: str
    price: float
    category_id: strawberry.Private[int]   # schema la expose aagaadhu

    @strawberry.field
    async def category(self, info: strawberry.Info) -> Optional[Category]:
        row = await info.context["category_loader"].load(self.category_id)
        return Category(id=row["id"], name=row["name"]) if row else None

def to_product(p: dict) -> Product:
    return Product(id=p["id"], name=p["name"], price=p["price"], category_id=p["category_id"])

@strawberry.input
class CreateProductInput:
    name: str
    price: float
    category_id: int

@strawberry.type
class Query:
    @strawberry.field
    def products(self) -> list[Product]:
        return [to_product(p) for p in data.get_products()]

    @strawberry.field
    def product(self, id: strawberry.ID) -> Optional[Product]:
        p = data.get_product(int(id))
        return to_product(p) if p else None

@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_product(self, input: CreateProductInput) -> Product:
        return to_product(data.create_product(input.name, input.price, input.category_id))

schema = strawberry.Schema(query=Query, mutation=Mutation)