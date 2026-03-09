from fastapi import FastAPI, Depends, HTTPException
from schemas import Todo as TodoSchema, TodoCreate
from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
from models import Todo as TodoModel

Base.metadata.create_all(bind = engine)
# Create tables if they don't exist / 
# Reads metadata from all models, sends CREATE TABLE query to DB.

app = FastAPI()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST - Create TODO
@app.post("/todos/", response_model=TodoSchema)
def create(todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = TodoModel(**todo.dict()) # Convert Pydantic model to ORM model, '**' unpacks the dict
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo) 
    return db_todo # Return the created TODO item

# GET all TODOS
@app.get("/todos/", response_model=list[TodoSchema])
def read_todos(db:Session = Depends(get_db)):
    return db.query(TodoModel).all()

# GET TODO by ID
@app.get("/todos/{todo_id}", response_model=TodoSchema)
def read_todo_by_id(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

# PUT - Update TODO by ID
@app.put("/todos/{todo_id}", response_model=TodoSchema)
def update_todo(todo_id: int, updated: TodoCreate, db:Session = Depends(get_db)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    for key, value in updated.dict().items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo

# DELETE - Delete TODO by ID
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"detail": "Todo deleted"}


"""
Flow:

FastAPI receives JSON

Converts JSON → TodoCreate (Pydantic)

Validates types

Injects DB session

Converts Pydantic → SQLAlchemy model

Commits to DB

Returns response_model (Todo schema)

Closes session


| Layer            | File        | Responsibility         |
| ---------------- | ----------- | ---------------------- |
| API Layer        | main.py     | Request handling       |
| Validation Layer | schema.py   | Input/Output structure |
| DB Layer         | model.py    | Table structure        |
| Connection Layer | database.py | DB config              |

"""