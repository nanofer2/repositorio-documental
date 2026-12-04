# Repositorio documental

Aplicación web para organizar y consultar documentos, sus categorías, versiones, archivos y palabras clave. El proyecto usa Flask y SQLAlchemy, con MySQL como base de datos y almacenamiento de archivos en el servidor.

## Información académica

| | |
|---|---|
| **Proyecto** | Repositorio de documentación técnica y manuales de ingeniería |
| **Institución** | Universidad Santo Tomás — Tunja |
| **Programa** | Maestría en Ingeniería |
| **Periodo** | 2026-II |
| **Autor** | Diego Fernando Rodríguez Vargas |

## Tecnologías

- **Python** y **Flask** para la aplicación web.
- **Flask-SQLAlchemy** para el mapeo entre modelos y base de datos.
- **Flask-Migrate** y **Alembic** para las migraciones del esquema.
- **Flask-WTF** para protección CSRF.
- **PyMySQL** como controlador de MySQL.
- **python-dotenv** para cargar configuración local desde `.env`.
- **Jinja2** para las plantillas HTML de Flask.

## Arquitectura

```text
app/
├── models/       Modelos de datos y relaciones SQLAlchemy
├── routes/       Rutas HTTP organizadas por recurso (blueprints)
├── services/     Lógica de negocio y operaciones de aplicación
├── templates/    Plantillas Jinja2
├── static/       Recursos estáticos, como CSS, JavaScript e imágenes
└── tests/        Pruebas automatizadas
migrations/       Historial de migraciones de la base de datos
instance/         Archivos locales y documentos cargados (no se versiona)
config.py         Configuración Flask y conexión SQLAlchemy
run.py            Punto de entrada de la aplicación
```

Las rutas deben recibir las solicitudes HTTP y delegar las operaciones de datos y reglas de negocio en `services`. Los modelos representan las tablas y relaciones. Actualmente `run.py` inicia la aplicación y el blueprint de documentos sirve la página de listado; organiza las nuevas operaciones CRUD por recurso en `app/routes/` y su lógica correspondiente en `app/services/`.

## Requisitos

- Python 3.10 o posterior.
- MySQL 8 o compatible, con una base de datos creada y un usuario con permisos sobre ella.
- Git, para clonar el repositorio.

## Obtener el proyecto

Clona el repositorio y entra en su carpeta:

```bash
git clone <URL_DEL_REPOSITORIO>
cd repositorio-documental
```

Si ya tienes el código descargado, abre una terminal en la raíz del proyecto, donde están `run.py` y `requirements.txt`.

## Crear el entorno virtual

### macOS

Desde la raíz del proyecto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

También puedes entrar al proyecto primero usando su ruta local. Sustituye la ruta del ejemplo por la ubicación en tu equipo:

```bash
cd "/Users/tu_usuario/ruta/al/repositorio-documental"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Windows PowerShell

Desde la raíz del proyecto:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si PowerShell bloquea la activación del entorno, puedes usar el intérprete del entorno directamente sin cambiar la política de ejecución:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Windows Símbolo del sistema (CMD)

```bat
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Para salir del entorno virtual en cualquier sistema, ejecuta `deactivate`.

## Configurar variables de entorno

La aplicación carga `.env` desde la raíz del proyecto. Crea ese archivo a partir de la plantilla y reemplaza los valores de ejemplo por la configuración local de MySQL.

### macOS

```bash
cp .env.example .env
```

### Windows PowerShell

```powershell
Copy-Item .env.example .env
```

### Windows CMD

```bat
copy .env.example .env
```

Edita `.env` y configura estas variables:

| Variable | Descripción | Ejemplo local |
|---|---|---|
| `SECRET_KEY` | Clave secreta para Flask y CSRF. Usa un valor aleatorio y privado. | `una_clave_larga_y_aleatoria` |
| `MYSQL_ADDON_HOST` | Host del servidor MySQL. | `127.0.0.1` |
| `MYSQL_ADDON_DB` | Base de datos previamente creada. | `repositorio_documental` |
| `MYSQL_ADDON_USER` | Usuario MySQL con permisos sobre la base. | `repo_user` |
| `MYSQL_ADDON_PASSWORD` | Contraseña del usuario MySQL. | `tu_contraseña` |
| `MYSQL_ADDON_PORT` | Puerto MySQL. | `3306` |
| `DOCUMENT_STORAGE_PATH` | Carpeta local para archivos documentales. | `instance/documentos` |
| `MAX_CONTENT_LENGTH_MB` | Tamaño máximo de carga en MB. | `50` |

Genera una clave secreta aleatoria con Python:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copia el valor generado en `SECRET_KEY` dentro de `.env`. La aplicación construye su conexión SQLAlchemy con las variables MySQL anteriores. `MYSQL_ADDON_URI`, aunque aparece en la plantilla, no se utiliza actualmente en `config.py`.

Antes de iniciar, crea la base de datos y verifica que el host, puerto, nombre, usuario y contraseña coincidan con `.env`. Por ejemplo, desde un cliente MySQL:

```sql
CREATE DATABASE repositorio_documental CHARACTER SET utf8mb4;
```

## Migraciones

La carpeta `migrations/` está prevista para guardar las migraciones, pero actualmente no contiene scripts versionados. Si vas a comenzar a administrar el esquema con Flask-Migrate y todavía no has inicializado migraciones en este checkout, inicializa la carpeta una sola vez y crea la migración inicial:

```bash
flask --app run.py db init
flask --app run.py db migrate -m "esquema inicial"
flask --app run.py db upgrade
```

Revisa y guarda en Git los archivos generados en `migrations/`. Para cambios posteriores en los modelos, genera una migración y aplícala:

```bash
flask --app run.py db migrate -m "descripcion del cambio"
flask --app run.py db upgrade
```

No ejecutes `db init` de nuevo si la carpeta ya está inicializada. Revisa cada archivo de migración antes de aplicarlo, especialmente en cambios de columnas o datos existentes. Si la base de datos ya tiene tablas creadas manualmente, verifica cómo alinearla con la migración inicial antes de ejecutar `db upgrade`.

## Iniciar la aplicación

Con el entorno virtual activo y `.env` configurado:

```bash
python run.py
```

Abre [http://127.0.0.1:5000](http://127.0.0.1:5000). La aplicación escucha en `127.0.0.1` y el modo de depuración está activado por `run.py`, por lo que este comando es para desarrollo local.

## Archivos ignorados por Git

El `.gitignore` del proyecto ya excluye, entre otros, `.env`, entornos virtuales (`.venv/`, `venv/`), caché de Python, archivos de `instance/`, cargas locales, bases SQLite y archivos de IDE o sistema operativo. `.env.example` permanece versionado como plantilla.

No subas `.env`, contraseñas, claves secretas ni documentos cargados al repositorio. Si agregas nuevos directorios de datos locales, inclúyelos en `.gitignore`.

## Estructura sugerida para CRUD

Para incorporar un recurso, conserva la separación de responsabilidades:

1. Define o actualiza la entidad en `app/models/`.
2. Implementa las operaciones y validaciones en `app/services/<recurso>_service.py`.
3. Expón los endpoints en `app/routes/<recurso>.py` usando un blueprint.
4. Registra el blueprint en `app/__init__.py` y agrega o actualiza plantillas bajo `app/templates/` si la interfaz es HTML.
5. Crea y aplica una migración cuando cambie el esquema.
