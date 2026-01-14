from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional


app = FastAPI()

class Todo(BaseModel):
    id: int
    title: str
    description: str
    completed: bool = False


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    completed: Optional[bool] = None

todos = []

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/todos/", response_model=List[Todo])
async def get_todos():
    return todos

@app.post("/todos/", response_model=Todo)
async def create_todo(todo: Todo):
    todos.append(todo)
    return todo

@app.put("/todos/{todo_id}", response_model=Todo)
async def update_todo(todo_id: int, updated_todo: TodoUpdate):
    for i, todo in enumerate(todos):
        if todo.id == todo_id:
            updated = { **updated_todo, **todos[i] }
            todos[i] = updated
            return updated_todo
        
    raise HTTPException(status_code=404, detail="Todo not found")

@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int):
    for i, todo in enumerate(todos):
        if todo.id == todo_id:
            del todos[i]
            return {"message": "Todo deleted successfully"}
    raise HTTPException(status_code=404, detail="Todo not found")