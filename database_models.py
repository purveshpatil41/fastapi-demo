from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column

Base = declarative_base()
class Product(Base):

    __tablename__ = "product"

    # id = Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    # name = Column(String)
    # description = Column(String)
    # price = Column(Float)
    # quantity = Column(Integer)

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(String)
    price: Mapped[float] = mapped_column(Float)
    quantity: Mapped[int] = mapped_column(Integer)
