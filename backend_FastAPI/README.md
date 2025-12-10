# Backend - Gestor de Gimnasio (FastAPI)

API REST desarrollada con FastAPI para la gestión de rutinas y ejercicios de gimnasio.

## 📋 Requisitos Previos

- Python 3.9 o superior
- PostgreSQL (o SQLite para desarrollo local)

## 🚀 Configuración Inicial

### 1. Crear y Activar el Entorno Virtual

Desde la carpeta raíz del proyecto (`Gestor Gimnasio`):

```bash
# Crear el entorno virtual en la carpeta backend
python -m venv backend_FastAPI\venv

# Activar el entorno virtual
# En Windows PowerShell:
backend_FastAPI\venv\Scripts\Activate.ps1

# En Windows CMD:
backend_FastAPI\venv\Scripts\activate.bat
```

### 2. Instalar Dependencias

Con el entorno virtual activado:

```bash
cd backend_FastAPI
pip install -r requirements.txt
```

### 3. Configurar Variables de Entorno

Crea un archivo `.env` en la carpeta `backend_FastAPI` con la siguiente configuración:

```env
# Base de datos
DATABASE_URL=sqlite:///./gimnasio.db

# JWT Secret (cambiar en producción)
SECRET_KEY=tu_clave_secreta_super_segura_aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Para PostgreSQL, usa:
```env
DATABASE_URL=postgresql://usuario:password@localhost:5432/gimnasio_db
```

## 🏃‍♂️ Ejecutar el Servidor

Con el entorno virtual activado:

```bash
# Desde la carpeta backend_FastAPI
uvicorn main:app --reload

# O especificando host y puerto
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

El servidor estará disponible en: `http://localhost:8000`

## 📚 Documentación de la API

Una vez el servidor esté corriendo, puedes acceder a:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🗂️ Estructura del Proyecto

```
backend_FastAPI/
├── models/              # Modelos de datos (SQLModel)
│   ├── usuario.py
│   ├── rutinas.py
│   └── ejercicios.py
├── routes/              # Endpoints de la API
│   ├── auth.py         # Autenticación y registro
│   ├── usuarios.py     # Gestión de usuarios
│   ├── rutinas.py      # CRUD de rutinas
│   └── ejercicios.py   # CRUD de ejercicios
├── repository/          # Lógica de acceso a datos
│   ├── rutinas.py
│   └── ejercicios.py
├── scripts/             # Scripts de utilidad
│   ├── seed_global_exercises.py
│   └── seed_rpg_routines.py
├── main.py             # Punto de entrada de la aplicación
├── database.py         # Configuración de la base de datos
├── auth.py             # Utilidades de autenticación
└── requirements.txt    # Dependencias del proyecto
```

## 🔑 Endpoints Principales

### Autenticación
- `POST /auth/register` - Registrar nuevo usuario
- `POST /auth/login` - Iniciar sesión

### Rutinas
- `GET /rutinas` - Listar todas las rutinas
- `GET /rutinas/{id}` - Obtener rutina específica
- `POST /rutinas` - Crear nueva rutina
- `PUT /rutinas/{id}` - Actualizar rutina
- `DELETE /rutinas/{id}` - Eliminar rutina

### Ejercicios
- `GET /ejercicios` - Listar todos los ejercicios
- `GET /ejercicios/{id}` - Obtener ejercicio específico
- `POST /ejercicios` - Crear nuevo ejercicio
- `PUT /ejercicios/{id}` - Actualizar ejercicio
- `DELETE /ejercicios/{id}` - Eliminar ejercicio

### Usuarios
- `GET /usuarios/me` - Obtener perfil del usuario actual
- `PUT /usuarios/me` - Actualizar perfil

## 🛠️ Scripts Útiles

### Crear un Usuario Manualmente

```bash
python scripts/create_user.py
```

### Poblar Base de Datos con Ejercicios Globales

```bash
python scripts/seed_global_exercises.py
```

### Poblar Base de Datos con Rutinas RPG

```bash
python scripts/seed_rpg_routines.py
```

## 🔧 Desarrollo

### Crear las Tablas Manualmente

```bash
python create_tables.py
```

### Ver Ejercicios en la Base de Datos

```bash
python dump_exercises.py
```

## 📦 Dependencias Principales

- **FastAPI**: Framework web moderno y rápido
- **SQLModel**: ORM basado en SQLAlchemy y Pydantic
- **Uvicorn**: Servidor ASGI
- **python-jose**: Manejo de JWT
- **passlib**: Hashing de contraseñas
- **psycopg**: Driver de PostgreSQL
- **python-dotenv**: Manejo de variables de entorno

## ⚠️ Notas Importantes

1. **Entorno Virtual**: Siempre activa el entorno virtual antes de trabajar en el proyecto
2. **Base de Datos**: Al iniciar el servidor por primera vez, las tablas se crean automáticamente
3. **Datos Iniciales**: El servidor carga automáticamente ejercicios y rutinas predefinidas en el primer inicio
4. **CORS**: Configurado para aceptar peticiones desde cualquier origen (cambiar en producción)

## 🐛 Solución de Problemas

### Error: "No module named 'fastapi'"
- Asegúrate de tener el entorno virtual activado
- Reinstala las dependencias: `pip install -r requirements.txt`

### Error de Base de Datos
- Verifica que la URL de la base de datos en `.env` sea correcta
- Si usas PostgreSQL, asegúrate de que el servidor esté corriendo

### Puerto 8000 en Uso
- Cambia el puerto: `uvicorn main:app --reload --port 8001`
