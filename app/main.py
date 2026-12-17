from fastapi import FastAPI
from app.routers import products, tickets
from fastapi.middleware.cors import CORSMiddleware

from app.routers import products

app = FastAPI(title="Product API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router)
app.include_router(tickets.router)


@app.get("/")
def health():
    return {"status": "ok"}