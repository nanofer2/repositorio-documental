from flask import Blueprint, jsonify, request, send_file

from app.routes import confirmacion_requerida
from app.services import almacenamiento_service, archivo_documento_service

archivos_bp = Blueprint("archivos", __name__)


def _json(archivo):
    return {
        "idarchivo_documento": archivo.idarchivo_documento,
        "idversion_documento": archivo.idversion_documento,
        "nombre_archivo": archivo.nombre_archivo,
        "formato": archivo.formato,
        "tamanio": archivo.tamanio,
        "checksum": archivo.checksum,
    }


@archivos_bp.get("/version/<int:idversion_documento>")
def listar(idversion_documento):
    archivos = archivo_documento_service.listar_archivos_version(idversion_documento)
    return jsonify([_json(a) for a in archivos])


@archivos_bp.post("/version/<int:idversion_documento>")
def cargar(idversion_documento):
    try:
        archivo = almacenamiento_service.guardar_archivo(
            request.files.get("archivo"), idversion_documento
        )
        return jsonify(_json(archivo)), 201
    except ValueError as error:
        return jsonify(error=str(error)), 400


@archivos_bp.get("/<int:idarchivo_documento>/descargar")
def descargar(idarchivo_documento):
    archivo = archivo_documento_service.obtener_archivo(idarchivo_documento)
    ruta = almacenamiento_service.obtener_ruta_archivo(idarchivo_documento)
    if archivo is None or ruta is None:
        return jsonify(error="Archivo no encontrado."), 404
    return send_file(ruta, as_attachment=True, download_name=archivo.nombre_archivo)


@archivos_bp.delete("/<int:idarchivo_documento>")
def eliminar(idarchivo_documento):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    if not almacenamiento_service.eliminar_archivo(idarchivo_documento):
        return jsonify(error="Archivo no encontrado."), 404
    return "", 204
