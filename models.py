from pydantic import BaseModel  #Pydantic is used to control, validate, and document data.
#we need a separate calss of product for data validation and separate class of product for sqlalchemy
class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int

