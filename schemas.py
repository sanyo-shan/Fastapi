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
        orm_mode = True # To convert python objects to JSON-compatible dicts

