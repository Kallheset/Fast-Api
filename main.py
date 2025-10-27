from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

app = FastAPI(
    title="API de tareas",
    description="API para gestionar tareas - Dia 1",
    version="1.0.0"
)

#Modelos Pydantic
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = None
    completed: bool = False

class Task(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime

#Base de datos en memoria temporal
tasks_db: List[Task] = []
next_id = 1

#Rutas de la API
@app.get("/")
async def root():
    return{
        "message": "API de Tareas - FastAPI",
        "endpoints": {
            "GET /tasks": "Listar todas las tareas",
            "POST /tasks": "Crear una nueva tarea",
            "GET /tasks/{task_id}": "Obtener una tarea por ID"
        }

    }

@app.get("/tasks", response_model=List[Task])
async def get_tasks():
    """Obtener todas las tareas"""
    return tasks_db

@app.post("/tasks", response_model=Task, status_code=201)
async def create_task(task: TaskCreate):
    """Crear una nueva tarea"""
    global next_id

    new_task = Task(
        id=next_id,
        title=task.title,
        description=task.description,
        completed=task.completed,
        created_at=datetime.now()
    )

    tasks_db.append(new_task)
    next_id += 1

    return new_task

@app.get("/tasks/{task_id}", response_model=Task)
async def get_task(task_id: int):
    """Obtener una tarea especifica por ID"""
    for task in tasks_db:
        if task.id == task_id:
            return task
        
    raise HTTPException(status_code=404, detail="Tarea no encontrada")
