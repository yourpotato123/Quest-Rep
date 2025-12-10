# Frontend - Gestor Gimnasio

Aplicación web Single Page Application (SPA) construida con **React 18** y **Vite**.

## Características

-   **Glassmorphism UI**: Diseño moderno y transparente con CSS puro.
-   **Gestión de Estado**: Hooks personalizados (`useRutinas`, `useEjercicios`).
-   **PDF Export**: Generación de reportes PDF en el cliente (`jspdf`).
-   **React Router**: Navegación fluida sin recargas.

## Instalación Local

1.  Instalar dependencias:
    ```bash
    npm install
    ```

## Ejecución

```bash
npm run dev
```
La aplicación corre en `http://localhost:5173`.

## Configuración

La URL del backend se configura en `src/api/axiosClient.js`.
Por defecto intenta leer `import.meta.env.VITE_API_URL` o usa `http://localhost:8000`.

Para producción/Docker, esta variable se puede inyectar al momento de construir o usar el default si el proxy Nginx está configurado.

## Estructura

-   `src/components`: Componentes UI reutilizables (Modales, Cards).
-   `src/pages`: Vistas principales (Lista de Rutinas, Edición).
-   `src/hooks`: Lógica de negocio y llamadas a API encapsuladas.
-   `src/utils`: Utilidades como el generador de PDF.
