from pydantic import BaseModel
from datetime import datetime

class ProductCreate(BaseModel):
    name:str
    category:str
    price:float
    quantity:int
    
class ProductResponse(ProductCreate):
    id:int
    
    class Config:
        orm_mode=True
        
class SalesCreate(BaseModel):
    product_name:str
    quantity:int
    
class SalesResponse(BaseModel):
    id:int
    product_name:str
    quantity:int
    total_price:float
    created_at:datetime
    
    class Config:
        orm_mode=True