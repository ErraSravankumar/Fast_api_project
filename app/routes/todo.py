from fastapi import APIRouter
from app.models.todo import Todo
from app.database.db import todos

router = APIRouter()

@router.get("/todos")
def get_todos():
    return todos

@router.post("/todos")
def create_todo(todo: Todo):
    todos.append(todo)
    return {"message": "Todo added", "data": todo}

@router.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo
            return {"message": "Todo updated"}
    return {"message": "Todo not found"}

@router.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            todos.remove(todo)
            return {"message": "Todo deleted"}
    return {"message": "Todo not found"}