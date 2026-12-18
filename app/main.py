from fastapi import FastAPI, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter
from app.gql.versioning import GraphQLVersionMiddleware
from app.routers import products, tickets
from app.gql.context import get_context
from app.dependencies import verify_api_key
from app.gql.v1.schema import schema as schema_v1
from app.gql.v2.schema import schema as schema_v2

app = FastAPI(title="Product API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(GraphQLVersionMiddleware)
app.include_router(products.router)
app.include_router(tickets.router)


async def graphql_auth(request: Request):
    if request.method == "GET":      
        return
    verify_api_key(request.headers.get("x-api-key"))   


app.include_router(
    GraphQLRouter(schema_v1, context_getter=get_context, allow_queries_via_get=False),
    prefix="/graphql/v1",
    dependencies=[Depends(graphql_auth)],
)

app.include_router(
    GraphQLRouter(schema_v2, context_getter=get_context, allow_queries_via_get=False),
    prefix="/graphql/v2",
    dependencies=[Depends(graphql_auth)],
)


@app.get("/")
def health():
    return {"status": "ok"}