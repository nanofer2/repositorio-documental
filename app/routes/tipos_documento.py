from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for

from app.extensions import db
from app.routes import confirmacion_requerida
from app.services import tipo_documento_service as service

tipos_documento_bp = Blueprint("tipos_documento", __name__)


def _json(tipo):
    return {
        "idtipo_documento": tipo.idtipo_documento,
        "nombre": tipo.nombre,
        "descripcion": tipo.descripcion,
    }


@tipos_documento_bp.get("/")
def listar():
    tipos = service.listar_tipos_documento()
    if request.accept_mimetypes.best == "text/html":
        return render_template("tipos_documento/listado.html", tipos=tipos, error=None)
    return jsonify([_json(tipo) for tipo in tipos])


@tipos_documento_bp.get("/nuevo")
def nuevo():
    return render_template("tipos_documento/formulario.html", tipo=None, error=None)


@tipos_documento_bp.post("/")
def crear():
    datos = request.get_json(silent=True) or request.form.to_dict()
    nombre = datos.get("nombre") or ""
    if not isinstance(nombre, str) or not nombre.strip():
        mensaje = "El nombre del tipo documental es obligatorio."
        if not request.is_json:
            return render_template("tipos_documento/formulario.html", tipo=None, error=mensaje), 400
        return jsonify(error=mensaje), 400
    tipo = service.crear_tipo_documento({
        "nombre": nombre.strip(),
        "descripcion": (datos.get("descripcion") or "").strip() or None,
    })
    if not request.is_json:
        flash("Tipo documental creado correctamente.", "success")
        return redirect(url_for("tipos_documento.listar"))
    return jsonify(_json(tipo)), 201


@tipos_documento_bp.get("/<int:idtipo_documento>")
def obtener(idtipo_documento):
    tipo = service.obtener_tipo_documento(idtipo_documento)
    return (jsonify(_json(tipo)), 200) if tipo else (jsonify(error="Tipo no encontrado."), 404)


@tipos_documento_bp.route("/<int:idtipo_documento>", methods=["PUT", "PATCH"])
def actualizar(idtipo_documento):
    tipo = service.actualizar_tipo_documento(idtipo_documento, request.get_json(silent=True) or {})
    return (jsonify(_json(tipo)), 200) if tipo else (jsonify(error="Tipo no encontrado."), 404)


@tipos_documento_bp.route("/<int:idtipo_documento>/editar", methods=["GET", "POST"])
def editar(idtipo_documento):
    tipo = service.obtener_tipo_documento(idtipo_documento)
    if tipo is None:
        return jsonify(error="Tipo no encontrado."), 404
    if request.method == "GET":
        return render_template("tipos_documento/formulario.html", tipo=tipo, error=None)
    nombre = request.form.get("nombre", "").strip()
    descripcion = request.form.get("descripcion", "").strip() or None
    if not nombre:
        return render_template("tipos_documento/formulario.html", tipo=tipo,
                               error="El nombre del tipo documental es obligatorio."), 400
    service.actualizar_tipo_documento(idtipo_documento,
                                      {"nombre": nombre, "descripcion": descripcion})
    flash("Tipo documental actualizado correctamente.", "success")
    return redirect(url_for("tipos_documento.listar"))


@tipos_documento_bp.post("/<int:idtipo_documento>/eliminar")
def eliminar_desde_formulario(idtipo_documento):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    try:
        if not service.eliminar_tipo_documento(idtipo_documento):
            return jsonify(error="Tipo no encontrado."), 404
        flash("Tipo documental eliminado correctamente.", "success")
        return redirect(url_for("tipos_documento.listar"))
    except Exception:
        db.session.rollback()
        flash("No se pudo eliminar: el tipo puede estar asociado a documentos.", "error")
        return redirect(url_for("tipos_documento.listar"))


@tipos_documento_bp.delete("/<int:idtipo_documento>")
def eliminar(idtipo_documento):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    try:
        if not service.eliminar_tipo_documento(idtipo_documento):
            return jsonify(error="Tipo no encontrado."), 404
        return "", 204
    except Exception:
        db.session.rollback()
        return jsonify(error="No se pudo eliminar: el tipo puede estar asociado a documentos."), 409
