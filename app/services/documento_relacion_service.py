"""Operaciones para vínculos entre documentos."""

from app.extensions import db
from app.models import Documento, DocumentoRelacion


def listar_relaciones(iddocumento):
    return DocumentoRelacion.query.filter(
        (DocumentoRelacion.iddocumento_origen == iddocumento)
        | (DocumentoRelacion.iddocumento_destino == iddocumento)
    ).all()


def crear_relacion(iddocumento_origen, iddocumento_destino, tipo_relacion):
    if iddocumento_origen == iddocumento_destino:
        raise ValueError("Un documento no puede relacionarse consigo mismo.")
    for iddocumento in (iddocumento_origen, iddocumento_destino):
        if db.session.get(Documento, iddocumento) is None:
            raise ValueError(f"No existe el documento {iddocumento}.")
    relacion = DocumentoRelacion(
        iddocumento_origen=iddocumento_origen,
        iddocumento_destino=iddocumento_destino,
        tipo_relacion=tipo_relacion,
    )
    db.session.add(relacion)
    db.session.commit()
    return relacion


def eliminar_relacion(iddocumento_relacion):
    relacion = db.session.get(DocumentoRelacion, iddocumento_relacion)
    if relacion is None:
        return False
    db.session.delete(relacion)
    db.session.commit()
    return True
