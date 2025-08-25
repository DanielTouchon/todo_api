from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from uuid import UUID, uuid4
from datetime import datetime

app = FastAPI()

class Todo(BaseModel):
    id: UUID
    title: str
    due_date: Optional[datetime] = None

class TodoCreate(BaseModel):
    title: str
    due_date: Optional[datetime] = None

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    due_date: Optional[datetime] = None

db: List[Todo] = []

@app.get("/")
def read_root():
    return {"message": "Welcome to the To-Do API!"}


@app.get("/todos", response_model=List[Todo])
def get_all_todos():
    return db

@app.post("/todos", response_model=Todo, status_code=201)
def create_todo(todo_item: TodoCreate):
    new_todo = Todo(id=uuid4(), title=todo_item.title, due_date=todo_item.due_date)
    db.append(new_todo)
    return new_todo

@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: UUID):
    for todo in db:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: UUID, todo_update: TodoUpdate):
    for index, todo in enumerate(db):
        if todo.id == todo_id:
            if todo_update.title is not None:
                db[index].title = todo_update.title
            if todo_update.due_date is not None:
                db[index].due_date = todo_update.due_date
            return db[index]
    raise HTTPException(status_code=404, detail="Todo not found")

@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: UUID):
    for index, todo in enumerate(db):
        if todo.id == todo_id:
            db.pop(index)
            return
    raise HTTPException(status_code=404, detail="Todo not found")