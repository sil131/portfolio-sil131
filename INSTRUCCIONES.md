# Guía de Instalación y Ejecución del Proyecto

Este documento contiene las instrucciones para instalar las dependencias y ejecutar el backend y el frontend de la aplicación de clasificados.

---

## 1. Backend (Django)

Sigue estos pasos desde la raíz del proyecto.

### a. Creación del Entorno Virtual

Es una buena práctica usar un entorno virtual para aislar las dependencias del proyecto.

```bash
# Navega al directorio del backend
cd backend

# Crea el entorno virtual (puedes nombrarlo 'venv', '.venv', o como prefieras)
python -m venv venv
```

### b. Activación del Entorno Virtual

**En macOS / Linux:**
```bash
source venv/bin/activate
```

**En Windows (Command Prompt):**
```bash
venv\\Scripts\\activate
```

*Deberías ver `(venv)` al principio de la línea de tu terminal si se activó correctamente.*

### c. Instalación de Dependencias

Instala todas las librerías de Python necesarias.

```bash
pip install -r requirements.txt
```

### d. Ejecución de Migraciones

Este comando creará la base de datos (un archivo `db.sqlite3` por defecto) y la estructura de tablas basada en los modelos de Django.

```bash
python manage.py migrate
```

### e. (Opcional) Creación de un Superusuario

Para acceder al panel de administración de Django en `/admin/`, necesitarás un superusuario.

```bash
python manage.py createsuperuser
```
Sigue las instrucciones para crear tu usuario y contraseña.

### f. Ejecución del Servidor de Desarrollo

```bash
python manage.py runserver
```

El backend estará funcionando en `http://127.0.0.1:8000`.

---

## 2. Frontend (Next.js)

Abre una **nueva terminal** para ejecutar estos comandos, también desde la raíz del proyecto.

### a. Navegación al Directorio

```bash
cd frontend
```

### b. Instalación de Dependencias de Node.js

Esto leerá el archivo `package.json` e instalará todas las librerías necesarias.

```bash
npm install
```

### c. Ejecución del Servidor de Desarrollo

```bash
npm run dev
```

El frontend estará funcionando en `http://localhost:3000`. Puedes abrir esta URL en tu navegador para ver la página de inicio. La aplicación se conectará automáticamente al backend que se está ejecutando en el puerto 8000.
