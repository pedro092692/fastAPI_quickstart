from fastapi import FastAPI
from routers import products, users

app = FastAPI(title="Test app")

app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(products.router, prefix="/products", tags=["Products"])


@app.get("/")
def home():
    return {"message": "Welcome to my API Pythonic"}
