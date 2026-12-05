from datetime import date

from flask import Blueprint, jsonify, request

from app.extensions import db
from app.routes import confirmacion_requerida
from app.services import version_documento_service as service

versiones_bp = Blueprint("versiones", __name__)


def _json(version):
    return {
        "idversion_documento": version.idversion_documento,
        "iddocumento": version.iddocumento,
        "numero_version": version.numero_version,
        "observaciones": version.observaciones,
        "fecha_publicacion": version.fecha_publicacion.isoformat() if version.fecha_publicacion else None,
        "es_version_vigente": bool(version.es_version_vigente),
    }


def _datos():
    datos = request.get_json(silent=True) or {}
    if datos.get("fecha_publicacion"):
        datos["fecha_publicacion"] = date.fromisoformat(datos["fecha_publicacion"])
    return datos


@versiones_bp.get("/documento/<int:iddocumento>")
def listar(iddocumento):
    return jsonify([_json(v) for v in service.listar_versiones(iddocumento)])


@versiones_bp.post("/documento/<int:iddocumento>")
def crear(iddocumento):
    try:
        version = service.crear_version(iddocumento, _datos())
        return jsonify(_json(version)), 201
    except (ValueError, TypeError) as error:
        db.session.rollback()
        return jsonify(error=str(error)), 400


@versiones_bp.get("/<int:idversion_documento>")
def obtener(idversion_documento):
    version = service.obtener_version(idversion_documento)
    return (jsonify(_json(version)), 200) if version else (jsonify(error="Versión no encontrada."), 404)


@versiones_bp.route("/<int:idversion_documento>", methods=["PUT", "PATCH"])
def actualizar(idversion_documento):
    try:
        version = service.actualizar_version(idversion_documento, _datos())
        return (jsonify(_json(version)), 200) if version else (jsonify(error="Versión no encontrada."), 404)
    except (ValueError, TypeError) as error:
        db.session.rollback()
        return jsonify(error=str(error)), 400


@versiones_bp.delete("/<int:idversion_documento>")
def eliminar(idversion_documento):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    try:
        if not service.eliminar_version(idversion_documento):
            return jsonify(error="Versión no encontrada."), 404
        return "", 204
    except Exception:
        db.session.rollback()
        return jsonify(error="No se pudo eliminar: la versión puede tener archivos asociados."), 409
