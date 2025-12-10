# Backend - Gestor Gimnasio API

API REST construida con **FastAPI** y **SQLModel** para gestionar rutinas y ejercicios.

## Características

-   **API Documentada**: Accede a Swagger UI en `/docs` o ReDoc en `/redoc`.
-   **Sin Autenticación**: API abierta para uso local simplificado.
-   **Persistencia**: Usa PostgreSQL (o compatible con SQLite cambiando `database.py`).
-   **Seeds**: Scripts automáticos para poblar la BD con rutinas temáticas (RPG).

## Instalación Local

1.  Crear entorno virtual:
    ```bash
    python -m venv .venv
    ```
2.  Activar entorno:
    -   Windows: `.\.venv\Scripts\Activate`
    -   Linux/Mac: `source .venv/bin/activate`
3.  Instalar dependencias:
    ```bash
    pip install -r requirements.txt
    ```

## Ejecución

```bash
uvicorn main:app --reload
```
El servidor corre en `http://localhost:8000`.

## Scripts

El sistema incluye scripts de inicialización en la carpeta `scripts/`:

-   `seed_rpg_routines.py`: Crea rutinas basadas en clases de RPG (Guerrero, Mago, etc.). Se ejecuta automáticamente al inicio si no hay datos.
-   `seed_global_exercises.py`: Carga un catálogo de ejercicios básicos.

## Estructura

-   `main.py`: Configuración de la APP y CORS.
-   `models/`: Definición de tablas y esquemas Pydantic.
-   `routes/`: Controladores de los endpoints.
-   `repository/`: Patrón repositorio para acceso a BD.
-   `database.py`: Configuración de conexión a BD.
