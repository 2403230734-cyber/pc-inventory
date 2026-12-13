
# PC Inventory - Proyecto Final Frontend 1

## Descripción

PC Inventory es una aplicación web que permite gestionar un inventario de componentes de computadoras, como procesadores, memorias RAM, tarjetas gráficas y unidades de almacenamiento.

El proyecto cuenta con un sistema de autenticación, filtros de búsqueda y operaciones para agregar, editar y eliminar productos.

## Tecnologías utilizadas

- HTML5 y CSS3
- JavaScript Vanilla
- Vite
- Python y Django
- SQLite
- API REST
- JWT
- CSS Grid y Flexbox

## Funcionalidades

- Registro e inicio de sesión de usuarios.
- Consulta de productos.
- Filtros por nombre, ciudad, categoría, precio y stock.
- Registro de nuevos productos.
- Edición y eliminación de productos.
- Almacenamiento de datos en SQLite.
- Validación de formularios.
- Diseño adaptable a dispositivos móviles.
- Cierre de sesión.

## Instalación y ejecución

### Backend

Abrir una terminal dentro del proyecto y ejecutar:

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py runserver
```

### Frontend

Abrir otra terminal desde la carpeta principal y ejecutar:

```powershell
cd frontend
npm install
npm run dev
```

Abrir la dirección que indique Vite en el navegador.

## Usuario de prueba

Credenciales exclusivas para el entorno local:

- Usuario: demo
- Contraseña: PcDemo2026!

## Estructura del proyecto

- backend: API, autenticación, modelos y base de datos.
- frontend: interfaz, estilos y comunicación con la API.

## Autor

Luis Carlos Perez Gomez

- Universidad: CESUN Universidad
- Carrera: Ingeniería en Desarrollo de Software
- Materia: Frontend 1
- Proyecto Final
- Año: 2026
