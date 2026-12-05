"""Operaciones para categorías jerárquicas."""

from app.extensions import db
from app.models import Categoria


def listar_categorias():
    return Categoria.query.order_by(Categoria.nombre).all()


def obtener_categoria(idcategoria):
    return db.session.get(Categoria, idcategoria)


def crear_categoria(nombre, idcategoriapadre=None):
    if idcategoriapadre is not None and obtener_categoria(idcategoriapadre) is None:
        raise ValueError("La categoría padre indicada no existe.")
    categoria = Categoria(nombre=nombre, idcategoriapadre=idcategoriapadre)
    db.session.add(categoria)
    db.session.commit()
    return categoria


def actualizar_categoria(idcategoria, datos):
    categoria = obtener_categoria(idcategoria)
    if categoria is None:
        return None
    padre_id = datos.get("idcategoriapadre", categoria.idcategoriapadre)
    if padre_id is not None and obtener_categoria(padre_id) is None:
        raise ValueError("La categoría padre indicada no existe.")
    visitados = set()
    ancestro_id = padre_id
    while ancestro_id is not None:
        if ancestro_id == idcategoria:
            raise ValueError("No se puede crear un ciclo en la jerarquía de categorías.")
        if ancestro_id in visitados:
            raise ValueError("La jerarquía existente contiene un ciclo.")
        visitados.add(ancestro_id)
        ancestro = obtener_categoria(ancestro_id)
        ancestro_id = ancestro.idcategoriapadre if ancestro else None
    for campo in ("nombre",):
        if campo in datos:
            setattr(categoria, campo, datos[campo])
    if "idcategoriapadre" in datos:
        categoria.idcategoriapadre = padre_id
    db.session.commit()
    return categoria


def eliminar_categoria(idcategoria):
    categoria = obtener_categoria(idcategoria)
    if categoria is None:
        return False
    db.session.delete(categoria)
    db.session.commit()
    return True
