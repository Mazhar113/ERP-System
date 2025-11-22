from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from . import models, database
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="inventory-service")
app.add_middleware(
    CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*']
)

# Simple startup: create tables
@app.on_event("startup")
def on_start():
    models.Base.metadata.create_all(bind=database.engine)

class ProductIn(BaseModel):
    sku: str
    name: str
    description: str = ""

@app.post("/products")
def create_product(payload: ProductIn):
    db = database.SessionLocal()
    p = models.Product(sku=payload.sku, name=payload.name, description=payload.description)
    db.add(p)
    db.commit()
    db.refresh(p)
    db.close()
    return {"id": p.id, "sku": p.sku, "name": p.name}

@app.get("/health")
def health():
    return {"status":"ok"}
