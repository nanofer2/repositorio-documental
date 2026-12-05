"""Utilidades compartidas por los blueprints HTTP."""

from flask import jsonify, request


def confirmacion_requerida():
    """Exige confirmación explícita antes de ejecutar una eliminación."""
    datos = request.get_json(silent=True) or {}
    confirmado = (
        request.args.get("confirmar", "").lower() == "si"
        or datos.get("confirmar") is True
        or request.form.get("confirmar") == "si"
    )
    if confirmado:
        return None
    return jsonify(
        error="Confirme la eliminación con ?confirmar=si o con {\"confirmar\": true}."
    ), 428
