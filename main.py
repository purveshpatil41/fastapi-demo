from fastapi import FastAPI, Depends    #'Depends' for dependency injection
from fastapi.middleware.cors import CORSMiddleware
from models import Product as ProductSchema
from database import session, engine
import database_models
from sqlalchemy.orm import Session  #for dependency injection

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    # allow_credentials=True,
    allow_methods=["*"],
    # allow_headers=["*"],
)

database_models.Base.metadata.create_all(bind=engine)   #this is like telling sqlalchemy hey create the table 

@app.get("/")
def greet():
    return "Hellow Purvesh"


products = [ 
ProductSchema(id=1, name="Phone", description="A smartphone", price=699.99, quantity=50),
ProductSchema(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
ProductSchema(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
ProductSchema(id=4, name="Table", description="A wooden table", price=199.99, quantity=20)]

#now we want to check if we have data in the table and if not we will populate 
def init_db():
    db = session()
    count = db.query(database_models.Product).count() #Using THIS database connection, run an operation on the Product table” and count() means :“Execute it and tell me how many number of rows exist” 

    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump())) #model_dump gives the dict and '**' unpacks it and gives key-value pairs, and we dont want to use products from models.py (cuz its for pydantic) 
            # we wanna use sqlalchemy products that are in database_models.py thats why we using method 'database_models.Product'
        
        db.commit() #to commit the changes after the loop
init_db()

#now we need to make a session and let it use by others and closed it when work is done
def get_db():
    db = session()
    try:
        yield db    #To wait for others to use database before closing it 
    finally:
        db.close()  #try and finally helps to execute db.close() no matter if something goes wrong with yield db

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):     #here we are using dependency injection (cuz we wanna use object of get.db)
    db_products = db.query(database_models.Product).all()        #db connection
        
    return db_products     

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return "Product not found "

@app.post("/products")
def add_product(product: ProductSchema, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, product: ProductSchema, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
        
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product added successfully"
    else:
        return "No product found"

@app.delete("/products/{id}")
def delete_product(id: int,  db: Session = Depends(get_db)):
        db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
        if db_product:
            db.delete(db_product)
            db.commit()
            return "Product deleted"
        return "Product not found"