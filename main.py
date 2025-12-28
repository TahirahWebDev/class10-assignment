from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from uuid import uuid4, UUID

app = FastAPI(title="Todo List API")

# --- Pydantic Models ---
class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    id: UUID

# --- In-memory Database ---
db: List[Todo] = []

# --- CRUD Operations ---

# CREATE: Add a new task
@app.post("/todos/", response_model=Todo, status_code=201)
def create_todo(todo: TodoCreate):
    new_todo = Todo(id=uuid4(), **todo.dict())
    db.append(new_todo)
    return new_todo

# READ: Get all tasks
@app.get("/todos/", response_model=List[Todo])
def get_all_todos():
    return db

# READ: Get a single task by ID
@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: UUID):
    for todo in db:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

# UPDATE: Modify an existing task
@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: UUID, updated_todo: TodoCreate):
    for index, todo in enumerate(db):
        if todo.id == todo_id:
            db[index] = Todo(id=todo_id, **updated_todo.dict())
            return db[index]
    raise HTTPException(status_code=404, detail="Todo not found")

# DELETE: Remove a task
@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: UUID):
    for index, todo in enumerate(db):
        if todo.id == todo_id:
            db.pop(index)
            return
    raise HTTPException(status_code=404, detail="Todo not found")