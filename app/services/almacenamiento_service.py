"""Almacenamiento local y metadatos de archivos documentales."""

import hashlib
from pathlib import Path
from uuid import uuid4

from flask import current_app
from werkzeug.utils import secure_filename

from app.extensions import db
from app.models import ArchivoDocumento, VersionDocumento


def guardar_archivo(archivo, idversion_documento):
    """Guarda un archivo de una versión y registra sus metadatos en la BD.

    `archivo` debe ser un objeto FileStorage recibido desde Flask.
    Devuelve el modelo ArchivoDocumento; lanza ValueError si falta información.
    """
    if not archivo or not archivo.filename:
        raise ValueError("Debe seleccionar un archivo.")
    version = db.session.get(VersionDocumento, idversion_documento)
    if version is None:
        raise ValueError("La versión del documento no existe.")

    nombre_original = secure_filename(archivo.filename)
    if not nombre_original:
        raise ValueError("El nombre del archivo no es válido.")

    carpeta = _carpeta_almacenamiento()
    carpeta.mkdir(parents=True, exist_ok=True)
    nombre_guardado = uuid4().hex
    extension = Path(nombre_original).suffix.lower()
    ruta = carpeta / f"{nombre_guardado}{extension}"

    try:
        archivo.save(ruta)
        checksum = _calcular_checksum(ruta)
        tamanio = ruta.stat().st_size
        registro = ArchivoDocumento(
            idversion_documento=version.idversion_documento,
            nombre_archivo=nombre_original[:45],
            formato=extension.lstrip(".")[:45],
            tamanio=str(tamanio),
            ubicacion=ruta.name[:45],
            checksum=checksum[:45],
        )
        db.session.add(registro)
        db.session.commit()
        return registro
    except Exception:
        db.session.rollback()
        ruta.unlink(missing_ok=True)
        raise


def obtener_ruta_archivo(idarchivo_documento):
    """Devuelve la ruta local de un archivo registrado, o None si no existe."""
    registro = db.session.get(ArchivoDocumento, idarchivo_documento)
    if registro is None or not registro.ubicacion:
        return None
    carpeta = _carpeta_almacenamiento()
    ruta = (carpeta / registro.ubicacion).resolve()
    if ruta.parent != carpeta or not ruta.is_file():
        return None
    return ruta


def eliminar_archivo(idarchivo_documento):
    """Elimina el archivo físico y su registro; retorna False si no existe."""
    registro = db.session.get(ArchivoDocumento, idarchivo_documento)
    if registro is None:
        return False
    ruta = obtener_ruta_archivo(idarchivo_documento)
    db.session.delete(registro)
    db.session.commit()
    if ruta is not None:
        ruta.unlink(missing_ok=True)
    return True


def _calcular_checksum(ruta):
    sha256 = hashlib.sha256()
    with ruta.open("rb") as contenido:
        for bloque in iter(lambda: contenido.read(1024 * 1024), b""):
            sha256.update(bloque)
    return sha256.hexdigest()


def _carpeta_almacenamiento():
    carpeta = Path(current_app.config["DOCUMENT_STORAGE_PATH"])
    if not carpeta.is_absolute():
        carpeta = Path(current_app.root_path).parent / carpeta
    return carpeta.resolve()
