# first we make a session when we have to connect to the database
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:12345678@localhost:5432/fastapi-demo"
engine = create_engine(db_url)
session = sessionmaker(autoflush=False, bind=engine) # prevents SQLAlchemy from auto-pushing changes before queries
# you need to call the create_engine function to create the Engine object, and then pass that object to sessionmaker as the bind parameter to create the session object.