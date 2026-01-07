from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from ..core.database import Base

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String, nullable=False)
    email = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    password = Column(String, nullable=False)