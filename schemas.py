from pydantic import BaseModel

class TodoBase(BaseModel): # Pydantic schema
    title: str
    description: str | None = None
    completed: bool = False

# Validation schema for creating a new Todo

# Inherits from TodoBase
class TodoCreate(TodoBase):
    pass

# Schema for reading a Todo from the database
class Todo(TodoBase):
    id: int
    class Config:
        from_attributes = True # To convert python objects to JSON-compatible dicts


"""
This controls what an user can send to the API (TodoCreate) and what they will receive back (Todo).

This is pydantic, not database

"""