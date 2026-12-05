"""Operaciones de versiones asociadas a un documento."""

from app.extensions import db
from app.models import Documento, VersionDocumento


def listar_versiones(iddocumento):
    return (
        VersionDocumento.query.filter_by(iddocumento=iddocumento)
        .order_by(VersionDocumento.fecha_publicacion.desc())
        .all()
    )


def obtener_version(idversion_documento):
    return db.session.get(VersionDocumento, idversion_documento)


def crear_version(iddocumento, datos):
    if db.session.get(Documento, iddocumento) is None:
        raise ValueError("El documento indicado no existe.")
    vigente = bool(datos.get("es_version_vigente", False))
    if vigente:
        VersionDocumento.query.filter_by(
            iddocumento=iddocumento, es_version_vigente=1
        ).update({"es_version_vigente": 0})
    version = VersionDocumento(
        iddocumento=iddocumento,
        numero_version=datos.get("numero_version"),
        observaciones=datos.get("observaciones"),
        fecha_publicacion=datos.get("fecha_publicacion"),
        es_version_vigente=1 if vigente else 0,
    )
    db.session.add(version)
    db.session.commit()
    return version


def actualizar_version(idversion_documento, datos):
    version = obtener_version(idversion_documento)
    if version is None:
        return None
    if datos.get("es_version_vigente"):
        VersionDocumento.query.filter(
            VersionDocumento.iddocumento == version.iddocumento,
            VersionDocumento.idversion_documento != version.idversion_documento,
        ).update({"es_version_vigente": 0})
    campos = ("numero_version", "observaciones", "fecha_publicacion")
    for campo in campos:
        if campo in datos:
            setattr(version, campo, datos[campo])
    if "es_version_vigente" in datos:
        version.es_version_vigente = 1 if datos["es_version_vigente"] else 0
    db.session.commit()
    return version


def eliminar_version(idversion_documento):
    version = obtener_version(idversion_documento)
    if version is None:
        return False
    db.session.delete(version)
    db.session.commit()
    return True
