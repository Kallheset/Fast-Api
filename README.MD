# 🚀 API de Tareas - FastAPI Learning

Proyecto del Día 1 de mi ruta de 90 días para Backend Python Developer.

## 📝 Descripción
API REST simple para gestionar tareas, construida con FastAPI.

## 🛠️ Tecnologías
- Python 3.11+
- FastAPI
- Uvicorn
- Pydantic

## 🚀 Instalación
```bash
# Clonar el repositorio
git clone <tu-repo>
cd fastapi-learning

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

## ▶️ Ejecutar
```bash
uvicorn main:app --reload
```

Visita: http://127.0.0.1:8000/docs

## 📋 Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Info de la API |
| GET | `/tasks` | Listar todas las tareas |
| POST | `/tasks` | Crear nueva tarea |
| GET | `/tasks/{id}` | Obtener tarea por ID |

## 📚 Lo que aprendí hoy
- [x] Setup de FastAPI
- [x] Modelos Pydantic para validación
- [x] Endpoints GET y POST
- [x] Path parameters
- [x] Documentación automática con Swagger
- [x] Manejo de errores con HTTPException

## 🎯 Próximos pasos (Día 2)
- Agregar PUT y DELETE
- Validaciones más complejas
- Refactorizar código