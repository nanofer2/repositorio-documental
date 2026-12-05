"""Consultas de metadatos de archivos registrados en el repositorio."""

from app.extensions import db
from app.models import ArchivoDocumento


def listar_archivos_version(idversion_documento):
    return (
        ArchivoDocumento.query.filter_by(idversion_documento=idversion_documento)
        .order_by(ArchivoDocumento.nombre_archivo)
        .all()
    )


def obtener_archivo(idarchivo_documento):
    return db.session.get(ArchivoDocumento, idarchivo_documento)
