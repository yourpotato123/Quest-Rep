# 🏋️ Gestor de Gimnasio

Sistema de gestión de rutinas y ejercicios de gimnasio, desarrollado con **FastAPI** (backend) y **React + Vite** (frontend).

## 📋 Descripción

Aplicación web simplificada y lista para usar que permite:
- **Gestión de Rutinas**: Crear, editar y eliminar rutinas semanales.
- **Catálogo de Ejercicios**: Base de datos de ejercicios con series, repeticiones, peso y notas.
- **Rutinas RPG**: 14 rutinas pre-generadas basadas en clases de RPG (Guerrero, Pícaro, Mago, etc.) para principiantes y avanzados.
- **Exportación a PDF**: Genera archivos PDF de tus rutinas al instante.
- **Interfaz Moderna**: Diseño atractivo con estilo "Glassmorphism".
- **Sin Autenticación**: Acceso directo e inmediato, ideal para uso personal o local.

---

## 🚀 Cómo Ejecutar el Proyecto

Puedes elegir entre usar **Docker** (recomendado para probar rápidamente) o ejecución **Local** (recomendado para desarrollo si tu PC no soporta virtualización).

### A. Opción Docker (Recomendada para Demo)

Si tienes Docker Desktop instalado y funcionando (con virtualización activada):

1.  Abre una terminal en la carpeta raíz del proyecto.
2.  Construye y levanta los contenedores:
    ```powershell
    docker-compose up --build
    ```
3.  Abre tu navegador en:
    -   **Frontend**: http://localhost (Puerto 80)
    -   **Backend API**: http://localhost:8000/docs (Swagger UI)

### B. Opción Local (Manual)

Si no puedes usar Docker, sigue estos pasos para correr el Backend y Frontend en paralelo.

#### 1. Backend (Python/FastAPI)

Necesitas Python 3.10+ instalado.

1.  Abre una terminal en `backend_FastAPI/`.
2.  Crea/Activa el entorno virtual:
    ```powershell
    # Windows
    # Si ya tienes venv:
    .\.venv\Scripts\Activate
    # O crea uno nuevo:
    python -m venv .venv
    .\.venv\Scripts\Activate
    ```
3.  Instala las dependencias:
    ```powershell
    pip install -r requirements.txt
    python -m pip install uvicorn[standard]
    ```
4.  Inicia el servidor:
    ```powershell
    python -m uvicorn main:app --reload
    ```
    El backend correrá en http://localhost:8000 (DB SQLite o Postgres según config, por defecto usará Postgres si tienes, o configura `.env`). **Nota**: Si usas local sin Postgres instalado, puedes necesitar configurar SQLite en `database.py` o instalar Postgres localmente. **Docker incluye Postgres automáticamente**.

#### 2. Frontend (React/Vite)

Necesitas Node.js 18+ instalado.

1.  Abre **otra** terminal en `frontend_React/gestor-gimnasio/`.
2.  Instala dependencias:
    ```powershell
    npm install
    ```
3.  Inicia el servidor de desarrollo:
    ```powershell
    npm run dev
    ```
4.  Abre http://localhost:5173 en tu navegador.

---

## 📁 Estructura del Proyecto

```
Gestor Gimnasio/
├── backend_FastAPI/          # API REST (FastAPI)
│   ├── models/               # Modelos de datos (SQLModel)
│   ├── routes/               # Endpoints
│   ├── repository/           # Lógica de datos
│   ├── scripts/              # Seeds de datos (RPG, Ejercicios)
│   └── main.py              # Entry point
│
├── frontend_React/
│   └── gestor-gimnasio/     # App React (Vite)
│       ├── src/
│       │   ├── components/  # Modales, Forms, Cards
│       │   ├── pages/       # Vistas (Rutinas, Detalle)
│       │   ├── hooks/       # Custom Hooks (useRutinas, useEjercicios)
│       │   └── api/         # Cliente Axios
│
├── docker-compose.yml       # Orquestación de contenedores
└── README.md                # Este archivo
```

## 🛠️ Tecnologías

-   **Backend**: Python, FastAPI, SQLModel (SQLAlchemy + Pydantic).
-   **Frontend**: React, Vite, CSS Modules / Vanilla CSS.
-   **Base de Datos**: PostgreSQL (via Docker) o adaptable a SQLite.
-   **Infraestructura**: Docker, Docker Compose, Nginx.

## 📝 Notas Adicionales

-   **Seeds Automáticos**: Al iniciar el backend, se comprueba si existen rutinas. Si está vacío, se cargan automáticamente las rutinas RPG (Guerrero, Monje, etc.) y ejercicios básicos.
-   **PDF**: La generación de PDF se hace completamente en el frontend usando `jspdf` y `jspdf-autotable`.

---
**¡Disfruta tu entrenamiento!** 🏋️‍♂️
