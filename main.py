from fastapi import FastAPI #ignore
from model import Product
app= FastAPI() #creating an instance of the FastAPI class and assigning it to the variable app

@app.get("/")  #decorator that defines a route for the root URL ("/") and specifies that it will handle GET requests
def greet(): #defining a function named greet that will be called when a GET request is made to the root URL ("/"). This function will return a welcome message as a string.
    return "Welcome to Web Application Development with Python!"

products=[
    Product(id=1,name="phone",description="budget phones",price=65000.0,quantity=10),
    Product(id=2,name="TV",description="LED TVs",price=35000.0,quantity=7),
    Product(id=3,name="Washing Machine",description="Automatic washing machine",price=30000.0,quantity=5),
    Product(id=4,name="Induction",description="Induction",price=10000.0,quantity=10),
    Product(id=5,name="Laptops",description="HPs",price=75000.0,quantity=12),
    Product(id=6,name="Refrigerator",description="Double door",price=55000.0,quantity=23)
    ]

@app.get("/products")
def get_all_products():
    return products

@app.get("/product/{id}")  
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product
    return "Product not found"

@app.post("/product")
def add_product(product: Product):
    products.append(product)
    return "Product added successfully"

@app.put("/product")
def update_product(id : int, product : Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product added successfully"
    return "No Product found"    

@app.delete("/product")
def delete_product(id : int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product delete successfully"
    return "Product not found"