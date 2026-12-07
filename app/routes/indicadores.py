"""Tableros e indicadores del repositorio documental."""

from flask import Blueprint, render_template
from sqlalchemy import func

from app.extensions import db
from app.models import Categoria, Documento, TipoDocumento

indicadores_bp = Blueprint("indicadores", __name__)


@indicadores_bp.route("/")
def tablero():
    total_documentos = Documento.query.count()
    total_activos = Documento.query.filter(Documento.estado == 1).count()
    total_inactivos = Documento.query.filter(Documento.estado == 0).count()
    total_sin_estado = Documento.query.filter(Documento.estado.is_(None)).count()
    total_categorizados = Documento.query.filter(Documento.idcategoria.isnot(None)).count()

    categorias = (
        db.session.query(Categoria.nombre, func.count(Documento.iddocumento).label("total"))
        .outerjoin(Documento, Documento.idcategoria == Categoria.idcategoria)
        .group_by(Categoria.idcategoria, Categoria.nombre)
        .order_by(func.count(Documento.iddocumento).desc(), Categoria.nombre)
        .all()
    )
    tipos = (
        db.session.query(TipoDocumento.nombre, func.count(Documento.iddocumento).label("total"))
        .outerjoin(Documento, Documento.idtipo_documento == TipoDocumento.idtipo_documento)
        .group_by(TipoDocumento.idtipo_documento, TipoDocumento.nombre)
        .order_by(func.count(Documento.iddocumento).desc(), TipoDocumento.nombre)
        .limit(8)
        .all()
    )
    sin_categoria = Documento.query.filter(Documento.idcategoria.is_(None)).count()
    sin_tipo = Documento.query.filter(Documento.idtipo_documento.is_(None)).count()

    colores_torta = ["#16a995", "#4d78a8", "#f0a44b", "#8b78c6", "#e06b75", "#54a979", "#50a6c2"]
    porciones_torta = [
        {"nombre": fila.nombre or "Sin nombre", "total": fila.total,
         "color": colores_torta[indice], "porcentaje": round(fila.total * 100 / total_documentos, 1) if total_documentos else 0}
        for indice, fila in enumerate(categorias[:7])
    ]
    total_otras = sum(fila.total for fila in categorias[7:])
    if total_otras:
        porciones_torta.append({
            "nombre": "Otras categorías", "total": total_otras, "color": "#98a5b3",
            "porcentaje": round(total_otras * 100 / total_documentos, 1) if total_documentos else 0,
        })
    if sin_categoria:
        porciones_torta.append({
            "nombre": "Sin categoría", "total": sin_categoria, "color": "#e4e9ef",
            "porcentaje": round(sin_categoria * 100 / total_documentos, 1) if total_documentos else 0,
        })
    acumulado = 0
    segmentos = []
    for porcion in porciones_torta:
        siguiente = acumulado + porcion["total"] * 100 / total_documentos if total_documentos else acumulado
        segmentos.append(f"{porcion['color']} {acumulado:.2f}% {siguiente:.2f}%")
        acumulado = siguiente
    gradiente_torta = ", ".join(segmentos) if segmentos else "#e4e9ef 0% 100%"

    max_categoria = max((fila.total for fila in categorias), default=0)
    max_tipo = max((fila.total for fila in tipos), default=0)

    return render_template(
        "indicadores/tablero.html",
        total_documentos=total_documentos,
        total_activos=total_activos,
        total_inactivos=total_inactivos,
        total_sin_estado=total_sin_estado,
        total_categorizados=total_categorizados,
        porcentaje_categorizados=round(total_categorizados * 100 / total_documentos) if total_documentos else 0,
        categorias=categorias,
        tipos=tipos,
        max_categoria=max_categoria,
        max_tipo=max_tipo,
        porciones_torta=porciones_torta,
        gradiente_torta=gradiente_torta,
        sin_categoria=sin_categoria,
        sin_tipo=sin_tipo,
    )
