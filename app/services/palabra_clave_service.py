"""Operaciones para el catálogo de palabras clave."""

from app.extensions import db
from app.models import PalabraClave


def listar_palabras_clave(termino=None):
    consulta = PalabraClave.query
    if termino:
        consulta = consulta.filter(PalabraClave.nombre.ilike(f"%{termino.strip()}%"))
    return consulta.order_by(PalabraClave.nombre).all()


def obtener_palabra_clave(idpalabra_clave):
    return db.session.get(PalabraClave, idpalabra_clave)


def crear_palabra_clave(nombre):
    nombre = nombre.strip()
    existente = PalabraClave.query.filter_by(nombre=nombre).first()
    if existente:
        return existente
    palabra = PalabraClave(nombre=nombre)
    db.session.add(palabra)
    db.session.commit()
    return palabra


def actualizar_palabra_clave(idpalabra_clave, nombre):
    palabra = obtener_palabra_clave(idpalabra_clave)
    if palabra is None:
        return None
    palabra.nombre = nombre.strip()
    db.session.commit()
    return palabra


def eliminar_palabra_clave(idpalabra_clave):
    palabra = obtener_palabra_clave(idpalabra_clave)
    if palabra is None:
        return False
    db.session.delete(palabra)
    db.session.commit()
    return True
