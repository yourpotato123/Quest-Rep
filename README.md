# 🏋️ Gestor de Gimnasio

Sistema completo de gestión de rutinas y ejercicios de gimnasio, desarrollado con **FastAPI** (backend) y **React + Vite** (frontend).

## 📋 Descripción

Aplicación web que permite a los usuarios:
- Crear y gestionar rutinas de ejercicios personalizadas
- Administrar catálogo de ejercicios
- Acceder a rutinas RPG temáticas pregeneradas
- Exportar rutinas a PDF

## 🐳 Despliegue con Docker (RECOMENDADO para producción)

¿Quieres ejecutar la aplicación rápidamente sin configurar Python, Node.js ni PostgreSQL?

### Inicio Rápido con Docker

```bash
# 1. Clonar el repositorio
git clone <url-del-repositorio>
cd "Gestor Gimnasio"

# 2. Levantar los contenedores
docker-compose up --build

# 3. Abrir en el navegador
# Frontend: http://localhost
# Backend API: http://localhost:8000
```

¡Eso es todo! La aplicación estará corriendo con:
- ✅ PostgreSQL configurado automáticamente
- ✅ Backend FastAPI listo
- ✅ Frontend React servido con nginx
- ✅ Datos persistentes entre reinicios

**Para más información**: Consulta [README-DOCKER.md](README-DOCKER.md) para instrucciones completas, comandos útiles y troubleshooting.

---

## ⚡ Inicio Rápido con VS Code Workspace (RECOMENDADO)

### Opción 1: Usar el Archivo Workspace (Más Fácil)

1. **Abrir el workspace**:
   - Haz doble clic en `Gestor-Gimnasio.code-workspace`
   - O desde VS Code: `File > Open Workspace from File...` y selecciona `Gestor-Gimnasio.code-workspace`

2. **Instalar extensiones recomendadas** (VS Code te lo preguntará automáticamente)

3. **El workspace ya está configurado con**:
   - ✅ Python interpreter apuntando al venv correcto
   - ✅ PYTHONPATH configurado automáticamente
   - ✅ Configuraciones de debugging para backend y frontend
   - ✅ Exclusiones de archivos optimizadas

4. **Continuar con la configuración inicial** (ver sección siguiente)

### Opción 2: Abrir Carpeta Normal

Si prefieres abrir la carpeta directamente, VS Code usará la configuración en `.vscode/settings.json` que también está configurada correctamente.

## 🚀 Inicio Rápido

### Requisitos Previos

- **Python 3.9+** (para el backend)
- **Node.js 18+** (para el frontend)
- **PostgreSQL** (opcional, se puede usar SQLite)

### Configuración Completa desde Cero

#### 1. Clonar o Abrir el Proyecto

Abre Visual Studio Code en la carpeta raíz del proyecto:

```bash
cd "d:\Visual Studio Code\Gestor Gimnasio"
code .
```

#### 2. Configurar el Backend

```bash
# Crear entorno virtual
python -m venv backend_FastAPI\venv

# Activar entorno virtual (Windows PowerShell)
backend_FastAPI\venv\Scripts\Activate.ps1

# Instalar dependencias
cd backend_FastAPI
pip install -r requirements.txt

# Crear archivo .env (opcional, para configuración personalizada)
# DATABASE_URL=sqlite:///./gimnasio.db
# SECRET_KEY=tu_clave_secreta

# Iniciar el servidor
uvicorn main:app --reload
```

El backend estará disponible en: **http://localhost:8000**

#### 3. Configurar el Frontend

En una **nueva terminal**:

```bash
# Ir a la carpeta del frontend
cd frontend_React\gestor-gimnasio

# Instalar dependencias
npm install

# Iniciar servidor de desarrollo
npm run dev
```

El frontend estará disponible en: **http://localhost:5173**

## 📁 Estructura del Proyecto

```
Gestor Gimnasio/
├── backend_FastAPI/          # API REST con FastAPI
│   ├── venv/                 # Entorno virtual de Python (crear)
│   ├── models/               # Modelos de datos
│   ├── routes/               # Endpoints de la API
│   ├── repository/           # Lógica de acceso a datos
│   ├── scripts/              # Scripts de utilidad
│   ├── main.py              # Punto de entrada
│   ├── requirements.txt     # Dependencias Python
│   └── README.md            # Documentación del backend
│
└── frontend_React/
    └── gestor-gimnasio/     # Aplicación React
        ├── src/             # Código fuente
        │   ├── components/  # Componentes reutilizables
        │   ├── pages/       # Páginas de la aplicación
        │   ├── services/    # Servicios de API
        │   └── styles/      # Estilos CSS
        ├── public/          # Archivos estáticos
        ├── package.json     # Dependencias Node
        └── README.md        # Documentación del frontend
```

## 🛠️ Tecnologías Utilizadas

### Backend
- **FastAPI**: Framework web moderno y rápido
- **SQLModel**: ORM basado en SQLAlchemy
- **PostgreSQL/SQLite**: Base de datos
- **JWT**: Autenticación con tokens
- **Uvicorn**: Servidor ASGI

### Frontend
- **React 19**: Biblioteca de UI
- **Vite**: Build tool y dev server
- **React Router**: Enrutamiento
- **Axios**: Cliente HTTP
- **jsPDF**: Generación de PDFs

## 📖 Documentación Detallada

- **[Backend README](backend_FastAPI/README.md)**: Configuración completa del backend, endpoints, y scripts
- **[Frontend README](frontend_React/gestor-gimnasio/README.md)**: Configuración del frontend, estructura, y características

## 🔧 Uso en Visual Studio Code

### Método Recomendado: Workspace File

**Abre el archivo `Gestor-Gimnasio.code-workspace`** en lugar de abrir la carpeta directamente.

**Ventajas**:
- ✅ **Python interpreter automáticamente configurado** al venv correcto
- ✅ **PYTHONPATH configurado** - Las importaciones funcionan sin problemas
- ✅ **Debugging preconfigurado** - Presiona F5 para iniciar backend o frontend
- ✅ **Multi-root workspace** - Navega fácilmente entre backend y frontend
- ✅ **Variables de entorno** configuradas automáticamente

### Activar el Entorno Virtual en VS Code

Si usas el workspace, el venv se activa automáticamente. Si no:

1. Abre la terminal integrada en VS Code (`Ctrl + ñ`)
2. Ejecuta:

```powershell
# Windows PowerShell
backend_FastAPI\venv\Scripts\Activate.ps1
```

3. Deberías ver `(venv)` al inicio de la línea

### Debugging con F5

Con el workspace abierto:

1. **Presiona F5** o ve a `Run and Debug`
2. Selecciona:
   - `🚀 Backend: FastAPI` - Inicia solo el backend
   - `🎨 Frontend: React Dev` - Inicia solo el frontend
   - `🏋️ Full Stack` - Inicia ambos simultáneamente

### Verificar Configuración

1. Abre cualquier archivo Python del backend
2. Verifica en la barra inferior que el intérprete sea: `venv (Python 3.x.x)`
3. Las importaciones deberían funcionar sin errores

### Trabajar con Múltiples Terminales

Para ejecutar backend y frontend simultáneamente:

1. **Terminal 1** (Backend):
   ```bash
   backend_FastAPI\venv\Scripts\Activate.ps1
   cd backend_FastAPI
   uvicorn main:app --reload
   ```

2. **Terminal 2** (Frontend):
   ```bash
   cd frontend_React\gestor-gimnasio
   npm run dev
   ```

## 🎯 Flujo de Trabajo Típico

1. **Iniciar Backend**:
   - Activar venv
   - Ejecutar `uvicorn main:app --reload`
   - Verificar en http://localhost:8000/docs

2. **Iniciar Frontend**:
   - Ejecutar `npm run dev`
   - Abrir http://localhost:5173

3. **Desarrollo**:
   - Los cambios en el backend se recargan automáticamente (--reload)
   - Los cambios en el frontend se reflejan instantáneamente (HMR de Vite)

## 🔐 Credenciales de Prueba

Puedes crear un usuario usando el script:

```bash
cd backend_FastAPI
python scripts/create_user.py
```

O registrarte directamente desde la interfaz web en `/register`.

## 📝 Características Principales

### Backend
- ✅ API RESTful completa
- ✅ Autenticación JWT
- ✅ CRUD de rutinas y ejercicios
- ✅ Rutinas RPG pregeneradas
- ✅ Ejercicios globales predefinidos
- ✅ Documentación automática (Swagger/ReDoc)

### Frontend
- ✅ Interfaz moderna con glassmorphism
- ✅ Autenticación y registro
- ✅ Gestión completa de rutinas
- ✅ Gestión completa de ejercicios
- ✅ Exportación a PDF
- ✅ Diseño responsive
- ✅ Rutas protegidas

## 🐛 Solución de Problemas Comunes

### No puedo activar el venv

**Problema**: Error al ejecutar `Activate.ps1`

**Solución**: Ejecuta esto en PowerShell como administrador:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### El backend no se conecta a la base de datos

**Solución**: Verifica el archivo `.env` en `backend_FastAPI/` o usa SQLite por defecto.

### El frontend no puede conectarse al backend

**Solución**: 
- Verifica que el backend esté corriendo en http://localhost:8000
- Revisa la configuración de CORS en `backend_FastAPI/main.py`

### Error "Module not found" en Python

**Solución**:
```bash
# Asegúrate de tener el venv activado
backend_FastAPI\venv\Scripts\Activate.ps1
pip install -r backend_FastAPI\requirements.txt
```

### Error "Module not found" en Node

**Solución**:
```bash
cd frontend_React\gestor-gimnasio
rm -rf node_modules package-lock.json
npm install
```

## 📞 Soporte

Para más información, consulta los README específicos:
- [Backend README](backend_FastAPI/README.md)
- [Frontend README](frontend_React/gestor-gimnasio/README.md)

## 📄 Licencia

Este proyecto es de uso educativo.

---

**¡Listo para empezar!** 🚀

1. Activa el venv del backend
2. Inicia el backend con `uvicorn main:app --reload`
3. Inicia el frontend con `npm run dev`
4. Abre http://localhost:5173 y comienza a usar la aplicación
