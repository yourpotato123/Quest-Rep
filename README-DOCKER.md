# 🐳 Despliegue con Docker - Gestor de Gimnasio

Guía completa para ejecutar la aplicación usando Docker y Docker Compose.

## 📋 Requisitos Previos

- **Docker** instalado (versión 20.10 o superior)
- **Docker Compose** instalado (versión 2.0 o superior)

### Verificar instalación

```bash
docker --version
docker-compose --version
```

## 🚀 Inicio Rápido

### 1. Clonar el Repositorio

```bash
git clone <url-del-repositorio>
cd "Gestor Gimnasio"
```

### 2. Levantar los Contenedores

```bash
docker-compose up --build
```

Esto iniciará automáticamente:
- ✅ **PostgreSQL** en el puerto `5432`
- ✅ **Backend (FastAPI)** en el puerto `8000`
- ✅ **Frontend (React + nginx)** en el puerto `80`

### 3. Acceder a la Aplicación

Abre tu navegador en:
- **Frontend**: http://localhost
- **Backend API**: http://localhost:8000
- **Documentación API**: http://localhost:8000/docs

## 📁 Arquitectura de Contenedores

```
┌─────────────────────────────────────────┐
│         Frontend (React + nginx)        │
│              Puerto: 80                  │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│         Backend (FastAPI)                │
│              Puerto: 8000                │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│       Base de Datos (PostgreSQL)         │
│              Puerto: 5432                │
└─────────────────────────────────────────┘
```

## 🔧 Comandos Útiles

### Iniciar en segundo plano (detached mode)

```bash
docker-compose up -d
```

### Ver logs en tiempo real

```bash
# Todos los servicios
docker-compose logs -f

# Solo backend
docker-compose logs -f backend

# Solo frontend
docker-compose logs -f frontend

# Solo base de datos
docker-compose logs -f db
```

### Detener los contenedores

```bash
docker-compose down
```

### Detener y eliminar volúmenes (⚠️ borra la base de datos)

```bash
docker-compose down -v
```

### Reconstruir contenedores

```bash
docker-compose up --build
```

### Ejecutar comandos dentro de un contenedor

```bash
# Backend
docker-compose exec backend bash

# Base de datos
docker-compose exec db psql -U postgres -d gymRutinas_db

# Frontend (nginx)
docker-compose exec frontend sh
```

### Ver estado de los contenedores

```bash
docker-compose ps
```

## ⚙️ Configuración

### Variables de Entorno

Las variables de entorno están configuradas en `docker-compose.yml`. Si necesitas personalizarlas:

1. Copia el archivo de ejemplo:
   ```bash
   cp .env.docker.example .env.docker
   ```

2. Edita `.env.docker` con tus valores

3. Modifica `docker-compose.yml` para usar el archivo `.env.docker`:
   ```yaml
   env_file:
     - .env.docker
   ```

### Cambiar Puertos

Edita `docker-compose.yml` y modifica la sección `ports`:

```yaml
services:
  frontend:
    ports:
      - "3000:80"  # Cambiar puerto del frontend a 3000
  
  backend:
    ports:
      - "8080:8000"  # Cambiar puerto del backend a 8080
  
  db:
    ports:
      - "5433:5432"  # Cambiar puerto de PostgreSQL a 5433
```

## 🗄️ Persistencia de Datos

Los datos de PostgreSQL se almacenan en un **volumen Docker** llamado `postgres_data`. Esto significa que:

- ✅ Los datos persisten entre reinicios de contenedores
- ✅ Los datos se mantienen incluso si detienes los contenedores con `docker-compose down`
- ⚠️ Los datos se eliminan si ejecutas `docker-compose down -v`

### Backup de la Base de Datos

```bash
# Crear backup
docker-compose exec db pg_dump -U postgres gymRutinas_db > backup.sql

# Restaurar backup
docker-compose exec -T db psql -U postgres gymRutinas_db < backup.sql
```

## 🔍 Troubleshooting

### Error: Puerto ya en uso

Si ves un error como `port is already allocated`:

1. Verifica qué proceso está usando el puerto:
   ```bash
   # Windows
   netstat -ano | findstr :80
   netstat -ano | findstr :8000
   
   # Linux/Mac
   lsof -i :80
   lsof -i :8000
   ```

2. Detén el proceso o cambia el puerto en `docker-compose.yml`

### Error: No se puede conectar a la base de datos

1. Verifica que el contenedor de PostgreSQL esté corriendo:
   ```bash
   docker-compose ps db
   ```

2. Revisa los logs:
   ```bash
   docker-compose logs db
   ```

3. Espera a que PostgreSQL esté completamente iniciado (puede tardar unos segundos)

### Error: El frontend no se conecta al backend

1. Verifica que el backend esté corriendo:
   ```bash
   docker-compose logs backend
   ```

2. Verifica la configuración de nginx en `nginx.conf`

3. Reconstruye los contenedores:
   ```bash
   docker-compose down
   docker-compose up --build
   ```

### Limpiar todo y empezar de cero

```bash
# Detener y eliminar contenedores, redes y volúmenes
docker-compose down -v

# Eliminar imágenes construidas
docker-compose down --rmi all

# Reconstruir desde cero
docker-compose up --build
```

## 🌐 Despliegue en Producción

### Consideraciones de Seguridad

1. **Cambiar credenciales de PostgreSQL**:
   - Edita las variables `POSTGRES_PASSWORD`, `DB_PASS` en `docker-compose.yml`

2. **Cambiar SECRET_KEY del backend**:
   - Genera una clave segura: `openssl rand -hex 32`
   - Actualiza la variable de entorno en el backend

3. **Usar HTTPS**:
   - Configura un reverse proxy (nginx, Traefik, Caddy)
   - Obtén certificados SSL (Let's Encrypt)

4. **No exponer puertos innecesarios**:
   - Elimina la exposición del puerto de PostgreSQL (5432) en producción
   - Solo expón el puerto del frontend (80/443)

### Ejemplo de docker-compose para producción

```yaml
version: '3.8'

services:
  db:
    image: postgres:15-alpine
    restart: always
    environment:
      POSTGRES_PASSWORD: ${DB_PASSWORD}  # Usar variable de entorno
    volumes:
      - postgres_data:/var/lib/postgresql/data
    # NO exponer puerto en producción
    
  backend:
    build:
      context: .
      dockerfile: Dockerfile.backend
    restart: always
    environment:
      DB_PASS: ${DB_PASSWORD}
      SECRET_KEY: ${SECRET_KEY}
    # NO exponer puerto directamente
    
  frontend:
    build:
      context: .
      dockerfile: Dockerfile.frontend
    restart: always
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./ssl:/etc/nginx/ssl  # Certificados SSL
```

## 📚 Recursos Adicionales

- [Documentación de Docker](https://docs.docker.com/)
- [Documentación de Docker Compose](https://docs.docker.com/compose/)
- [FastAPI en Docker](https://fastapi.tiangolo.com/deployment/docker/)
- [React en Docker](https://create-react-app.dev/docs/deployment/#docker)

## 🆘 Soporte

Si encuentras problemas:

1. Revisa los logs: `docker-compose logs -f`
2. Verifica el estado: `docker-compose ps`
3. Consulta la sección de Troubleshooting arriba
4. Revisa los READMEs del [backend](backend_FastAPI/README.md) y [frontend](frontend_React/gestor-gimnasio/README.md)

---

**¡Listo!** 🎉 Tu aplicación debería estar corriendo en http://localhost
