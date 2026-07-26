from sqlalchemy.orm import Session
import models
import schema

def create_product(db:Session,product:schema.ProductCreate):
    db_product=models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


def get_products(db:Session):
    return db.query(models.Product).all()

def create_sales(db:Session,sale:schema.SalesCreate):
    product=db.query(models.Product).filter(
        models.Product.name==sale.product_name
    ).first()
    
    if not product:
        return None
    
    if product.quantity<sale.quantity:
        return "Not enough stock"
    
    total=product.price * sale.quantity
    product.quantity-=sale.quantity
    
    db_sale=models.Sale(
        product_name=product.name,
        quantity=sale.quantity,
        total_price=total
    )
    
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    
    return db_sale


def get_sales(db:Session):
    return db.query(models.Sale).all() 