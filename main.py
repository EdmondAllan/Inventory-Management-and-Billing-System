from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session

import models
import schema
import crud

from db import engine, SessionLocal,Base
Base.metadata.create_all(bind=engine)

app=FastAPI()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
@app.get("/")
def home():
    return {"messagge":"Inventory & Billing API Running"}


@app.post("/products")
def add_product(product:schema.ProductCreate,db:Session=Depends(get_db)):
    return crud.create_product(db,product)

@app.get("/products")
def get_products(db:Session=Depends(get_db)):
    return crud.get_products(db)
        
@app.post("/sales")
def create_sale(sale:schema.SalesCreate,db:Session=Depends(get_db)):
    return crud.create_sales(db,sale)

@app.get("/sales")
def get_sales(db:Session=Depends(get_db)):
    return crud.get_sales(db)