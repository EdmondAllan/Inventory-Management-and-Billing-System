import streamlit as st
import requests
import pandas as pd


API_URL="http://127.0.0.1:8000"

st.set_page_config(
    page_title="Inventory Billing System",
    layout="wide"
)

st.title("Inventory & Billing System")

menu=st.sidebar.selectbox(
    "Menu",
    [
        "Dashboard",
        "Add Product",
        "View Product",
        "Create Bill",
        "Sales History"
    ]
)

if menu=="Dashboard":
    products=requests.get(f"{API_URL}/products").json()
    sales=requests.get(f"{API_URL}/sales").json()
    
    total_products=len(products)
    total_sales=len(sales)
    
    revenue=sum(s["total_price"]for s in sales)
    
    col1,col2,col3=st.columns(3)
    col1.metric("Products",total_products)
    col1.metric("Sales",total_sales)
    col1.metric("Revenue",f"${revenue}")
    
elif menu=="Add Product":
    st.subheader("Add Product")
    name=st.text_input("Product Name")
    category=st.text_input("Product Category")
    price=st.text_input("Product Price")
    quantity=st.text_input("Product Quantity")
    
    if st.button("Add Product"):
        data={
            "name":name,
            "category":category,
            "price":price,
            "quantity":quantity
        }
        
        response=requests.post(f"{API_URL}/products",json=data)
        
        st.success("Product Added Successfully")
        
elif menu=="View Product":
    st.subheader("Inventory")
    products=requests.get(f"{API_URL}/products").json()
    df=pd.DataFrame(products)
    st.dataframe(df)
    
elif menu=="Create Bill":
    st.subheader("Billing")
    products=requests.get(f"{API_URL}/products").json()
    product_names=[p["name"] for p in products]
    
    selected_product=st.selectbox(
        "Select Product",
        product_names
    )
    
    quantity=st.number_input(
        "Quantity",
        min_value=1
    )
    
    if st.button("Generate Bill"):
        data={
            "product_name":selected_product,
            "quantity":quantity
        }
        response=requests.post(f"{API_URL}/sales",json=data)
        st.success("Bill Generated")
        
        st.json(response.json())
    
elif menu=="Sales History":
    st.subheader("Sales")    
    sales=requests.get(f"{API_URL}/sales").json()
    df=pd.DataFrame(sales)
    st.dataframe(df)