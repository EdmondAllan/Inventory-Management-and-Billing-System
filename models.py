from sqlalchemy import Column,Integer,String,Float,DateTime
from db import Base
from datetime import datetime

class Product(Base):
    __tablename__="products"
    id = Column(Integer,primary_key=True,index=True)
    name=Column(String,unique=True)
    category=Column(String)
    price=Column(Float)
    quantity=Column(Integer)
    
class Sale(Base):
    __tablename__="sales" 
 
    id = Column(Integer,primary_key=True,index=True)
    product_name=Column(String,unique=True)
    total_price=Column(Float)
    quantity=Column(Integer)
    created_at=Column(DateTime,default=datetime.utcnow)