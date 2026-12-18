import os
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from app.main import app
from app.gql import data

load_dotenv()
client = TestClient(app)
H = {"x-api-key": os.getenv("API_KEY", "")}


def gql(path, query, headers=H):
    return client.post(path, json={"query": query}, headers=headers)


# REST unchanged
def test_rest_products_works():
    r = client.get("/products", headers=H)
    assert r.status_code == 200

def test_rest_needs_api_key():
    r = client.get("/products")
    assert r.status_code in (401, 422)


# GraphQL v1 returns data
def test_v1_products_return_data():
    r = gql("/graphql/v1", "{ products { id name price category { name } } }")
    body = r.json()
    assert "errors" not in body
    assert len(body["data"]["products"]) >= 3

def test_v1_single_product():
    r = gql("/graphql/v1", "{ product(id: 1) { name } }")
    assert r.json()["data"]["product"]["name"] == "Laptop"

def test_v1_create_product_mutation():
    q = 'mutation { createProduct(input:{name:"Monitor", price:12000, categoryId:1}) { id name } }'
    r = gql("/graphql/v1", q)
    assert r.json()["data"]["createProduct"]["name"] == "Monitor"


# Versioning
def test_v1_has_no_title_field():
    r = gql("/graphql/v1", "{ products { title } }")
    assert "errors" in r.json()

def test_v2_has_title_and_old_name():
    r = gql("/graphql/v2", "{ products { id title name } }")
    body = r.json()
    assert "errors" not in body
    first = body["data"]["products"][0]
    assert first["title"] == first["name"]

# Header versioning 
def test_header_default_routes_to_v1():
    r = client.post("/graphql", json={"query": "{ products { title } }"}, headers=H)
    assert "errors" in r.json()          

def test_header_version_2_routes_to_v2():
    r = client.post(
        "/graphql",
        json={"query": "{ products { title } }"},
        headers={**H, "x-api-version": "2"},
    )
    assert "errors" not in r.json()

# Security
def test_graphql_without_key_is_401():
    r = client.post("/graphql/v1", json={"query": "{ products { id } }"})
    assert r.status_code == 401

def test_graphql_wrong_key_is_401():
    r = gql("/graphql/v1", "{ products { id } }", headers={"x-api-key": "wrong"})
    assert r.status_code == 401

#N+1 proof
def test_dataloader_batches_category_calls():
    data.calls["category"] = 0
    gql("/graphql/v1", "{ products { id category { name } } }")
    assert data.calls["category"] == 1