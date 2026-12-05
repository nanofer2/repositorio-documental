from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for

from app.extensions import db
from app.routes import confirmacion_requerida
from app.services import palabra_clave_service as service

palabras_clave_bp = Blueprint("palabras_clave", __name__)


def _json(palabra):
    return {"idpalabra_clave": palabra.idpalabra_clave, "nombre": palabra.nombre}


@palabras_clave_bp.get("/")
def listar():
    palabras = service.listar_palabras_clave(request.args.get("q"))
    if request.accept_mimetypes.best == "text/html":
        return render_template("palabras_clave/listado.html", palabras=palabras, error=None)
    return jsonify([_json(p) for p in palabras])


@palabras_clave_bp.get("/nueva")
def nueva():
    return render_template("palabras_clave/formulario.html", palabra=None, error=None)


@palabras_clave_bp.post("/")
def crear():
    datos = request.get_json(silent=True) or request.form.to_dict()
    nombre = datos.get("nombre") or ""
    if not isinstance(nombre, str) or not nombre.strip():
        if not request.is_json:
            return render_template("palabras_clave/formulario.html", palabra=None,
                                   error="El nombre es obligatorio."), 400
        return jsonify(error="El campo nombre es obligatorio."), 400
    palabra = service.crear_palabra_clave(nombre)
    if not request.is_json:
        flash("Palabra clave creada correctamente.", "success")
        return redirect(url_for("palabras_clave.listar"))
    return jsonify(_json(palabra)), 201


@palabras_clave_bp.get("/<int:idpalabra_clave>")
def obtener(idpalabra_clave):
    palabra = service.obtener_palabra_clave(idpalabra_clave)
    return (jsonify(_json(palabra)), 200) if palabra else (jsonify(error="Palabra clave no encontrada."), 404)


@palabras_clave_bp.route("/<int:idpalabra_clave>", methods=["PUT", "PATCH"])
def actualizar(idpalabra_clave):
    datos = request.get_json(silent=True) or {}
    if not datos.get("nombre", "").strip():
        return jsonify(error="El campo nombre es obligatorio."), 400
    try:
        palabra = service.actualizar_palabra_clave(idpalabra_clave, datos["nombre"])
        return (jsonify(_json(palabra)), 200) if palabra else (jsonify(error="Palabra clave no encontrada."), 404)
    except Exception:
        db.session.rollback()
        return jsonify(error="El nombre ya está asignado a otra palabra clave."), 409


@palabras_clave_bp.route("/<int:idpalabra_clave>/editar", methods=["GET", "POST"])
def editar(idpalabra_clave):
    palabra = service.obtener_palabra_clave(idpalabra_clave)
    if palabra is None:
        return jsonify(error="Palabra clave no encontrada."), 404
    if request.method == "GET":
        return render_template("palabras_clave/formulario.html", palabra=palabra, error=None)
    nombre = request.form.get("nombre", "").strip()
    if not nombre:
        return render_template("palabras_clave/formulario.html", palabra=palabra,
                               error="El nombre es obligatorio."), 400
    try:
        service.actualizar_palabra_clave(idpalabra_clave, nombre)
        flash("Palabra clave actualizada correctamente.", "success")
        return redirect(url_for("palabras_clave.listar"))
    except Exception:
        db.session.rollback()
        return render_template("palabras_clave/formulario.html", palabra=palabra,
                               error="Ese nombre ya está en uso."), 409


@palabras_clave_bp.post("/<int:idpalabra_clave>/eliminar")
def eliminar_desde_formulario(idpalabra_clave):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    try:
        if not service.eliminar_palabra_clave(idpalabra_clave):
            return jsonify(error="Palabra clave no encontrada."), 404
        flash("Palabra clave eliminada correctamente.", "success")
        return redirect(url_for("palabras_clave.listar"))
    except Exception:
        db.session.rollback()
        flash("No se pudo eliminar la palabra clave.", "error")
        return redirect(url_for("palabras_clave.listar"))


@palabras_clave_bp.delete("/<int:idpalabra_clave>")
def eliminar(idpalabra_clave):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    try:
        if not service.eliminar_palabra_clave(idpalabra_clave):
            return jsonify(error="Palabra clave no encontrada."), 404
        return "", 204
    except Exception:
        db.session.rollback()
        return jsonify(error="No se pudo eliminar la palabra clave."), 409
