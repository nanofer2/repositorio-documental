from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for

from app.extensions import db
from app.routes import confirmacion_requerida
from app.services import categoria_service as service

categorias_bp = Blueprint("categorias", __name__)


def _json(categoria):
    return {"idcategoria": categoria.idcategoria, "nombre": categoria.nombre, "idcategoriapadre": categoria.idcategoriapadre}


@categorias_bp.get("/")
def listar():
    categorias = service.listar_categorias()
    if request.accept_mimetypes.best == "text/html":
        return render_template("categorias/listado.html", categorias=categorias, error=None)
    return jsonify([_json(c) for c in categorias])


@categorias_bp.get("/nueva")
def nueva():
    return render_template("categorias/formulario.html", categoria=None,
                           categorias=service.listar_categorias(), error=None)


@categorias_bp.post("/")
def crear():
    datos = request.get_json(silent=True) or request.form.to_dict()
    nombre = datos.get("nombre") or ""
    if not isinstance(nombre, str) or not nombre.strip():
        mensaje = "El nombre de la categoría es obligatorio."
        if not request.is_json:
            return render_template("categorias/formulario.html", categoria=None,
                                   categorias=service.listar_categorias(), error=mensaje), 400
        return jsonify(error=mensaje), 400
    try:
        padre = datos.get("idcategoriapadre") or None
        categoria = service.crear_categoria(nombre.strip(), int(padre) if padre else None)
        if not request.is_json:
            flash("Categoría creada correctamente.", "success")
            return redirect(url_for("categorias.listar"))
        return jsonify(_json(categoria)), 201
    except ValueError as error:
        if not request.is_json:
            return render_template("categorias/formulario.html", categoria=None,
                                   categorias=service.listar_categorias(), error=str(error)), 400
        return jsonify(error=str(error)), 400


@categorias_bp.get("/<int:idcategoria>")
def obtener(idcategoria):
    categoria = service.obtener_categoria(idcategoria)
    return (jsonify(_json(categoria)), 200) if categoria else (jsonify(error="Categoría no encontrada."), 404)


@categorias_bp.route("/<int:idcategoria>", methods=["PUT", "PATCH"])
def actualizar(idcategoria):
    try:
        categoria = service.actualizar_categoria(idcategoria, request.get_json(silent=True) or {})
        return (jsonify(_json(categoria)), 200) if categoria else (jsonify(error="Categoría no encontrada."), 404)
    except ValueError as error:
        db.session.rollback()
        return jsonify(error=str(error)), 400


@categorias_bp.route("/<int:idcategoria>/editar", methods=["GET", "POST"])
def editar(idcategoria):
    categoria = service.obtener_categoria(idcategoria)
    if categoria is None:
        return jsonify(error="Categoría no encontrada."), 404
    categorias = [c for c in service.listar_categorias() if c.idcategoria != idcategoria]
    if request.method == "GET":
        return render_template("categorias/formulario.html", categoria=categoria,
                               categorias=categorias, error=None)
    datos = request.form.to_dict()
    padre = datos.get("idcategoriapadre") or None
    datos["idcategoriapadre"] = int(padre) if padre else None
    try:
        service.actualizar_categoria(idcategoria, datos)
        flash("Categoría actualizada correctamente.", "success")
        return redirect(url_for("categorias.listar"))
    except ValueError as error:
        db.session.rollback()
        return render_template("categorias/formulario.html", categoria=categoria,
                               categorias=categorias, error=str(error)), 400


@categorias_bp.post("/<int:idcategoria>/eliminar")
def eliminar_desde_formulario(idcategoria):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    try:
        if not service.eliminar_categoria(idcategoria):
            return jsonify(error="Categoría no encontrada."), 404
        flash("Categoría eliminada correctamente.", "success")
        return redirect(url_for("categorias.listar"))
    except Exception:
        db.session.rollback()
        flash("No se pudo eliminar: la categoría puede tener documentos o subcategorías.", "error")
        return redirect(url_for("categorias.listar"))


@categorias_bp.delete("/<int:idcategoria>")
def eliminar(idcategoria):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    try:
        if not service.eliminar_categoria(idcategoria):
            return jsonify(error="Categoría no encontrada."), 404
        return "", 204
    except Exception:
        db.session.rollback()
        return jsonify(error="No se pudo eliminar: la categoría puede tener documentos o subcategorías."), 409
