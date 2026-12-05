# Repositorio documental

Aplicación web para organizar y consultar documentación técnica, manuales, procedimientos y especificaciones de ingeniería. Permite administrar documentos y catálogos relacionados, guardar archivos anexos en el servidor y consultar la información mediante listados y consultas SQL especializadas.

## Información académica

| | |
|---|---|
| **Proyecto** | Repositorio de documentación técnica y manuales de ingeniería |
| **Institución** | Universidad Santo Tomás — Tunja |
| **Programa** | Maestría en Ingeniería |
| **Periodo** | 2026-II |
| **Autor** | Diego Fernando Rodríguez Vargas |

## Funcionalidades

- Landing responsiva con navegación lateral, navbar y accesos a los módulos del repositorio.
- Gestión de documentos: registro, consulta, búsqueda, filtros por categoría y tipo documental, edición y eliminación confirmada.
- Cada documento nuevo se registra junto con un archivo anexo. En la edición se puede cargar un archivo adicional, que queda como una nueva versión vigente.
- Los anexos se guardan bajo `instance/documentos` por defecto. Se pueden descargar desde la ficha del documento; si no hay un anexo disponible, la interfaz muestra una alerta.
- El límite de carga del servidor es **25 MB**. La variable `MAX_CONTENT_LENGTH_MB` permite establecer un límite menor, pero nunca uno mayor.
- Gestión de categorías jerárquicas, tipos documentales y palabras clave.
- SweetAlert2 muestra confirmaciones de eliminación y mensajes de resultado.
- Consultas especializadas para revisar la distribución y estado de la documentación.
- Protección CSRF en los formularios web.

Al eliminar un documento, el sistema elimina sus relaciones, versiones, metadatos de archivos y los archivos físicos asociados. Una categoría o tipo documental que todavía esté referenciado no se puede eliminar.

## Consultas especializadas

Las consultas están disponibles desde el menú **Consultas**:

1. **Documentos por categoría y tipo:** cuenta documentos agrupados por categoría y tipo documental.
2. **Versiones vigentes:** lista versiones vigentes con sus archivos asociados.
3. **Documentos sin versión vigente:** identifica documentos que no tienen una versión marcada como vigente.
4. **Carpetas por tipo documental:** muestra cada tipo como carpeta y los documentos como elementos dentro. Los documentos sin tipo aparecen en un grupo propio.
5. **Jerarquía de categorías:** representa categorías padre e hijas como carpetas, con documentos dentro de su categoría. Las categorías sin documentos y los documentos sin categoría también se muestran.

Las consultas 4 y 5 son vistas en forma de árbol. Al seleccionar un documento, se abre su ficha.

## Tecnologías y arquitectura

- **Python**, **Flask** y **Jinja2** para la aplicación web.
- **Flask-SQLAlchemy** para los modelos y consultas a la base de datos relacional.
- **Flask-Migrate** y **Alembic** para las migraciones.
- **Flask-WTF** para protección CSRF.
- **PyMySQL** como controlador de MySQL.
- **Bootstrap 5** para los componentes y diseño responsivo.
- **SweetAlert2** para las alertas de la interfaz.
- **python-dotenv** para leer la configuración local desde `.env`.

```text
app/
├── models/       Modelos de documentos, categorías, tipos, versiones y archivos
├── routes/       Rutas web y JSON agrupadas en blueprints
├── services/     Lógica de negocio, almacenamiento y consultas SQL
└── templates/    Landing, formularios, listados y vistas de consultas
config.py         Configuración de Flask, MySQL y límite de carga
run.py            Punto de entrada para desarrollo local
instance/         Archivos locales cargados; no se versiona
```

Las rutas reciben solicitudes HTTP y delegan las operaciones de datos a los servicios. Los modelos SQLAlchemy representan las tablas y relaciones del repositorio. Las páginas HTML se utilizan desde el navegador; las rutas de recursos también responden en JSON cuando el cliente lo solicita.

## Requisitos

- Python 3.10 o posterior.
- MySQL 8 o compatible, con una base de datos creada y un usuario con permisos sobre ella.
- Git.
- Conexión a internet en el navegador para cargar Bootstrap, SweetAlert2 y fuentes desde sus CDN.

## Obtener el proyecto

```bash
git clone <URL_DEL_REPOSITORIO>
cd repositorio-documental
```

Si ya tienes el proyecto, abre una terminal en la carpeta donde están `run.py` y `requirements.txt`.

## Crear el entorno virtual e instalar dependencias

### macOS y Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Windows CMD

```bat
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Para salir del entorno virtual, ejecuta `deactivate`.

## Configurar variables de entorno

Crea `.env` a partir de `.env.example`:

```bash
cp .env.example .env
```

En Windows puedes usar `Copy-Item .env.example .env` desde PowerShell o `copy .env.example .env` desde CMD. Luego configura los valores de la base de datos y genera una clave secreta privada.

| Variable | Descripción | Ejemplo local |
|---|---|---|
| `SECRET_KEY` | Clave secreta de Flask y CSRF. | `una_clave_larga_y_aleatoria` |
| `MYSQL_ADDON_HOST` | Host de MySQL. | `127.0.0.1` |
| `MYSQL_ADDON_DB` | Nombre de la base de datos. | `repositorio_documental` |
| `MYSQL_ADDON_USER` | Usuario con permisos sobre la base. | `repo_user` |
| `MYSQL_ADDON_PASSWORD` | Contraseña del usuario. | `tu_contraseña` |
| `MYSQL_ADDON_PORT` | Puerto de MySQL. | `3306` |
| `DOCUMENT_STORAGE_PATH` | Carpeta local de los anexos, relativa a la raíz del proyecto o absoluta. | `instance/documentos` |
| `MAX_CONTENT_LENGTH_MB` | Límite de carga en MB. Se puede bajar; el máximo está fijado en 25 MB. | `25` |

Genera una clave aleatoria con:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Crea la base de datos antes de iniciar la aplicación. Por ejemplo:

```sql
CREATE DATABASE repositorio_documental CHARACTER SET utf8mb4;
```

La conexión se construye a partir de las variables MySQL anteriores. `MYSQL_ADDON_URI` está en la plantilla por compatibilidad con ciertos proveedores, pero `config.py` actualmente construye la URI con las variables individuales.

## Migraciones

La carpeta `migrations/` está prevista para Flask-Migrate. Si aún no se inicializó para este checkout, crea las migraciones iniciales:

```bash
flask --app run.py db init
flask --app run.py db migrate -m "esquema inicial"
flask --app run.py db upgrade
```

No vuelvas a ejecutar `db init` si la carpeta ya está inicializada. Para cambios posteriores en los modelos:

```bash
flask --app run.py db migrate -m "descripcion del cambio"
flask --app run.py db upgrade
```

Revisa los scripts generados antes de aplicarlos. Si la base ya tiene tablas creadas manualmente, verifica cómo alinearla con la migración inicial antes de ejecutar `db upgrade`.

## Iniciar la aplicación

Con el entorno virtual activo y `.env` configurado:

```bash
python run.py
```

Abre [http://127.0.0.1:5000](http://127.0.0.1:5000). `run.py` habilita el modo de depuración y escucha en `127.0.0.1`; este comando está pensado para desarrollo local.

## Rutas principales

| Recurso | Rutas principales |
|---|---|
| Inicio | `/` |
| Documentos | `/documentos/`, `/documentos/nuevo`, `/documentos/<id>`, `/documentos/<id>/editar` |
| Categorías | `/categorias/`, `/categorias/nueva`, `/categorias/<id>/editar` |
| Tipos documentales | `/tipos-documento/`, `/tipos-documento/nuevo`, `/tipos-documento/<id>/editar` |
| Palabras clave | `/palabras-clave/`, `/palabras-clave/nueva`, `/palabras-clave/<id>/editar` |
| Consultas | `/consultas/` |
| Árbol por tipo | `/consultas/arbol-documentos-por-tipo` |
| Árbol por categoría | `/consultas/arbol-categorias` |
| Versiones vigentes | `/consultas/versiones-vigentes` |
| Sin versión vigente | `/consultas/documentos-sin-version-vigente` |
| Anexos | `/archivos/version/<id>` para listar/cargar; `/archivos/<id>/descargar` para descargar |

Los formularios web incluyen token CSRF. Las eliminaciones desde la interfaz piden confirmación. Las solicitudes `DELETE` de las rutas JSON también requieren confirmación mediante `?confirmar=si` o `{ "confirmar": true }`.

## Archivos locales y Git

Los archivos se guardan en `instance/documentos` por defecto. La carpeta `instance/` y los archivos cargados están excluidos de Git. No subas `.env`, contraseñas, claves secretas ni anexos al repositorio.
