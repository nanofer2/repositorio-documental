"""Operaciones para los tipos de documento."""

from app.extensions import db
from app.models import TipoDocumento


def listar_tipos_documento():
    return TipoDocumento.query.order_by(TipoDocumento.nombre).all()


def obtener_tipo_documento(idtipo_documento):
    return db.session.get(TipoDocumento, idtipo_documento)


def crear_tipo_documento(datos):
    tipo = TipoDocumento(
        nombre=datos.get("nombre"), descripcion=datos.get("descripcion")
    )
    db.session.add(tipo)
    db.session.commit()
    return tipo


def actualizar_tipo_documento(idtipo_documento, datos):
    tipo = obtener_tipo_documento(idtipo_documento)
    if tipo is None:
        return None
    for campo in ("nombre", "descripcion"):
        if campo in datos:
            setattr(tipo, campo, datos[campo])
    db.session.commit()
    return tipo


def eliminar_tipo_documento(idtipo_documento):
    tipo = obtener_tipo_documento(idtipo_documento)
    if tipo is None:
        return False
    db.session.delete(tipo)
    db.session.commit()
    return True
