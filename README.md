# PC Inventory — Proyecto final FrontEnd 1
Inventario de componentes de PC. Cliente Vite/JavaScript Vanilla y API Django REST con JWT, SQLite, proveedores (ForeignKey), categorías (ManyToMany) y productos por usuario.

## Ejecutar en Windows (PowerShell)
Requisitos: Python 3.10 o superior (recomendado 3.12/3.13), Node.js 22.12+ compatible con Vite 7, conexión a Internet para instalar dependencias. Abrir esta carpeta en VS Code. No hace falta Docker.

Terminal 1, desde la raíz:
```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```
Terminal 2, desde la raíz:
```powershell
cd frontend
npm install
npm run dev -- --port 5173
```
Abrir la dirección que muestra Vite (5173 a 5179 permitidos por CORS). Liberar el puerto 8000 si otro proyecto lo usa. Usuario de demostración: `demo`, contraseña inicial `PcDemo2026!` (solo para desarrollo local). Las cuentas nuevas tienen su propio inventario vacío. Los precios y proveedores de ejemplo son ficticios.

## Pruebas y evidencias
1. Registro con una cuenta nueva, acceso y estado vacío; luego cerrar sesión y acceder con demo para ver datos iniciales.
2. Login incorrecto y mensaje en pantalla; login correcto.
3. Catálogo con proveedores y etiquetas; filtrar por ciudad, categoría, precio y stock; limpiar filtros.
4. Crear un producto (seleccionar proveedor y varias categorías con Ctrl en Windows); editar precio o stock; recargar para comprobar persistencia.
5. Eliminar con confirmación; verificar que desaparece después de recargar.
6. F12 > Network: mostrar GET con parámetros, POST, PUT y DELETE exitosos, sin exponer tokens ni contraseñas.
7. Simular dispositivo móvil con Ctrl+Shift+M; cerrar sesión. Para verificar 401, sustituir el valor `access` en Session Storage por `invalido` y ejecutar una consulta.
8. Pruebas automatizadas: desde backend ejecutar `.\.venv\Scripts\python.exe manage.py test`.

## Arquitectura
- `frontend/src/api.js`: fetch, Bearer, errores y 401.
- `auth.js`: registro, login, perfil y cierre de sesión.
- `productos.js`: filtros URLSearchParams y CRUD.
- `ui.js`: render con map/join y escape de texto.
- `main.js`: eventos y estados; `style.css`: Grid, Flexbox y diseño responsivo.
- `backend/inventory`: modelos, serializadores, vistas, migración y datos demo.
- Endpoints: `/api/registro/`, `/api/token/`, `/api/perfil/`, `/api/logout/`, `/api/productos-catalogo/`, `/api/proveedores/`, `/api/categorias/`.
- Logout revoca refresh y borra la sesión local; el access JWT emitido expira en 30 minutos. Configuración destinada a desarrollo local, no producción.

## GitHub
Crear un repositorio nuevo vacío llamado `pc-inventory` en GitHub. Desde la raíz:
```powershell
git init
git add .
git commit -m "Proyecto final PC Inventory"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/pc-inventory.git
git push -u origin main
```
Sustituir TU_USUARIO. No subir .venv, node_modules, .env ni SQLite. Compartir el enlace real del repositorio y el PDF de evidencias. Para producción cambiar la clave secreta, desactivar DEBUG, configurar HTTPS y restringir CORS.
