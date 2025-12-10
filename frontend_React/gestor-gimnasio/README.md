# Frontend - Gestor de Gimnasio (React + Vite)

Aplicación web desarrollada con React y Vite para la gestión de rutinas y ejercicios de gimnasio.

## 📋 Requisitos Previos

- Node.js 18 o superior
- npm o yarn

## 🚀 Configuración Inicial

### 1. Instalar Dependencias

Desde la carpeta `frontend_React/gestor-gimnasio`:

```bash
npm install
```

### 2. Configurar Variables de Entorno (Opcional)

Si necesitas cambiar la URL del backend, crea un archivo `.env` en la carpeta `gestor-gimnasio`:

```env
VITE_API_URL=http://localhost:8000
```

Por defecto, la aplicación apunta a `http://localhost:8000`.

## 🏃‍♂️ Ejecutar el Servidor de Desarrollo

```bash
npm run dev
```

La aplicación estará disponible en: `http://localhost:5173`

## 🏗️ Compilar para Producción

```bash
npm run build
```

Los archivos compilados se generarán en la carpeta `dist/`.

### Vista Previa de la Compilación

```bash
npm run preview
```

## 🗂️ Estructura del Proyecto

```
gestor-gimnasio/
├── public/              # Archivos estáticos
│   └── fondo.jpg       # Imagen de fondo
├── src/
│   ├── components/      # Componentes reutilizables
│   │   ├── Navbar.jsx
│   │   ├── ProtectedRoute.jsx
│   │   └── ...
│   ├── pages/           # Páginas de la aplicación
│   │   ├── Auth/
│   │   │   ├── Login.jsx
│   │   │   └── Register.jsx
│   │   ├── Ejercicios/
│   │   │   ├── EjerciciosList.jsx
│   │   │   ├── EjercicioDetalle.jsx
│   │   │   ├── EjercicioCreate.jsx
│   │   │   └── EjercicioEdit.jsx
│   │   ├── Rutinas/
│   │   │   ├── RutinasList.jsx
│   │   │   ├── RutinaDetalle.jsx
│   │   │   ├── RutinaCreate.jsx
│   │   │   └── RutinaEdit.jsx
│   │   └── Home.jsx
│   ├── services/        # Servicios de API
│   │   └── api.js
│   ├── styles/          # Archivos CSS
│   │   ├── App.css
│   │   ├── Navbar.css
│   │   └── ...
│   ├── App.jsx          # Componente principal
│   ├── main.jsx         # Punto de entrada
│   └── index.css        # Estilos globales
├── index.html           # HTML principal
├── vite.config.js       # Configuración de Vite
└── package.json         # Dependencias y scripts
```

## 🎨 Características

- **Autenticación**: Login y registro de usuarios con JWT
- **Gestión de Rutinas**: Crear, editar, visualizar y eliminar rutinas de ejercicios
- **Gestión de Ejercicios**: CRUD completo de ejercicios personalizados
- **Rutinas RPG**: Sistema de rutinas temáticas pregeneradas
- **Exportación PDF**: Generar PDFs de rutinas con jsPDF
- **Diseño Moderno**: Interfaz con glassmorphism y fondo personalizado
- **Responsive**: Adaptado para dispositivos móviles y desktop

## 📦 Dependencias Principales

- **React 19**: Biblioteca de UI
- **React Router DOM**: Enrutamiento
- **Axios**: Cliente HTTP para consumir la API
- **jsPDF**: Generación de PDFs
- **jsPDF-AutoTable**: Tablas en PDFs
- **Vite**: Build tool y dev server

## 🔧 Scripts Disponibles

```bash
# Desarrollo
npm run dev          # Inicia servidor de desarrollo

# Producción
npm run build        # Compila para producción
npm run preview      # Vista previa de la compilación

# Linting
npm run lint         # Ejecuta ESLint
```

## 🌐 Rutas de la Aplicación

- `/` - Página de inicio
- `/login` - Iniciar sesión
- `/register` - Registrarse
- `/rutinas` - Lista de rutinas
- `/rutinas/:id` - Detalle de rutina
- `/rutinas/crear` - Crear nueva rutina
- `/rutinas/:id/editar` - Editar rutina
- `/ejercicios` - Lista de ejercicios
- `/ejercicios/:id` - Detalle de ejercicio
- `/ejercicios/crear` - Crear nuevo ejercicio
- `/ejercicios/:id/editar` - Editar ejercicio

## 🔑 Autenticación

La aplicación utiliza JWT (JSON Web Tokens) para la autenticación. El token se almacena en `localStorage` y se envía automáticamente en todas las peticiones a la API mediante un interceptor de Axios.

### Flujo de Autenticación

1. Usuario inicia sesión en `/login`
2. Backend devuelve un token JWT
3. Token se guarda en `localStorage`
4. Todas las peticiones incluyen el token en el header `Authorization`
5. Rutas protegidas verifican la existencia del token

## 🎨 Personalización de Estilos

Los estilos utilizan CSS moderno con:
- Variables CSS para colores y temas
- Glassmorphism para efectos de vidrio
- Gradientes y animaciones
- Diseño responsive con media queries

Para cambiar el fondo, reemplaza `public/fondo.jpg` con tu imagen preferida.

## ⚠️ Notas Importantes

1. **Backend Requerido**: El frontend necesita que el backend esté corriendo en `http://localhost:8000`
2. **CORS**: Asegúrate de que el backend tenga CORS configurado correctamente
3. **Token Expirado**: Si el token expira, el usuario será redirigido al login automáticamente

## 🐛 Solución de Problemas

### Error: "Cannot connect to backend"
- Verifica que el backend esté corriendo en `http://localhost:8000`
- Revisa la configuración de CORS en el backend

### Error: "Module not found"
- Ejecuta `npm install` para instalar todas las dependencias
- Elimina `node_modules` y `package-lock.json`, luego ejecuta `npm install` nuevamente

### Puerto 5173 en Uso
- Vite automáticamente usará el siguiente puerto disponible
- O especifica un puerto: `npm run dev -- --port 3000`

### Problemas con el Token
- Limpia el localStorage: Abre DevTools → Application → Local Storage → Clear
- Inicia sesión nuevamente

## 🚀 Próximos Pasos

1. Inicia el backend (ver README del backend)
2. Inicia el frontend con `npm run dev`
3. Abre `http://localhost:5173` en tu navegador
4. Regístrate o inicia sesión
5. ¡Comienza a crear tus rutinas!
