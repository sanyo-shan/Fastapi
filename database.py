from sqlalchemy import create_engine # Connect to the database
from sqlalchemy.orm import sessionmaker # Every session lets us interact with the database
from sqlalchemy.orm import declarative_base # Base class for ORM models
from dotenv import load_dotenv # Load environment variables from a .env file
import os # To access environment variables

load_dotenv(".env") # Load environment variables from .env file

DATABASE_URL = os.getenv("DATABASE_URL") # Get the database URL from environment variables
engine = create_engine(DATABASE_URL) # Create a database engine
SessionLocal = sessionmaker(bind=engine, autoflush=False) # Create a configured "Session"
Base = declarative_base() # Create a base class for ORM models

"""
sessionmaker - temporary session. Every request makes it own connection
    = Manages transactions
    = commits/rollbacks

"""