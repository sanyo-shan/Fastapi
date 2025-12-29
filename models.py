from sqlalchemy import Column, Integer, String, Boolean # Import necessary SQLAlchemy components
from database import Base # Import the Base class from database.py

class Todo(Base):  # Define the Todo model
    __tablename__ = "todos" # Define the table name
    id = Column(Integer, primary_key=True, index=True) # Primary key column
    title = Column(String, nullable=False) # Title column
    description = Column(String) # Description column
    completed = Column(Boolean, default=False) # Completed status column

    