from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import create_db_and_tables

# Routers
from routes.rutinas import router as rutinas_router
from routes.ejercicios import router as ejercicios_router
from routes.auth import router as auth_router
from routes.usuarios import router as usuarios_router
import models.usuario # Importar para que SQLModel detecte la tabla

app = FastAPI(title="API de Rutinas y Ejercicios")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar routers
app.include_router(rutinas_router)
app.include_router(ejercicios_router)
app.include_router(auth_router)
app.include_router(usuarios_router)

# Crear tablas y seed inicial al iniciar
@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    # Seed de rutinas RPG pregeneradas
    try:
        from scripts.seed_rpg_routines import seed_rpg_routines
        seed_rpg_routines()
    except Exception as e:
        print(f"⚠️  Error al crear rutinas RPG: {e}")

    # Seed de ejercicios globales pregenerados
    try:
        from scripts.seed_global_exercises import seed_global_exercises
        seed_global_exercises()
    except Exception as e:
        print(f"⚠️  Error al crear ejercicios globales: {e}")

# Endpoint raíz
@app.get("/")
def root():
    return {"message": "API de Rutinas y Ejercicios - FastAPI + SQLModel"}
