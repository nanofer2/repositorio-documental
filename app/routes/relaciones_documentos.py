from flask import Blueprint, jsonify, request

from app.extensions import db
from app.routes import confirmacion_requerida
from app.services import documento_relacion_service as service

relaciones_bp = Blueprint("relaciones_documentos", __name__)


def _json(relacion):
    return {
        "iddocumento_relacion": relacion.iddocumento_relacion,
        "iddocumento_origen": relacion.iddocumento_origen,
        "iddocumento_destino": relacion.iddocumento_destino,
        "tipo_relacion": relacion.tipo_relacion,
    }


@relaciones_bp.get("/documento/<int:iddocumento>")
def listar(iddocumento):
    return jsonify([_json(r) for r in service.listar_relaciones(iddocumento)])


@relaciones_bp.post("/")
def crear():
    datos = request.get_json(silent=True) or {}
    try:
        relacion = service.crear_relacion(
            int(datos["iddocumento_origen"]),
            int(datos["iddocumento_destino"]),
            datos.get("tipo_relacion"),
        )
        return jsonify(_json(relacion)), 201
    except (KeyError, TypeError, ValueError) as error:
        db.session.rollback()
        return jsonify(error=str(error)), 400


@relaciones_bp.delete("/<int:iddocumento_relacion>")
def eliminar(iddocumento_relacion):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    if not service.eliminar_relacion(iddocumento_relacion):
        return jsonify(error="Relación no encontrada."), 404
    return "", 204
