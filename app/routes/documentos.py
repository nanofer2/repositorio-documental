"""Rutas JSON para consultar y administrar documentos."""

from datetime import date

from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for

from app.extensions import db
from app.routes import confirmacion_requerida
from app.services import documento_service
from app.services import categoria_service, palabra_clave_service, tipo_documento_service
from app.services import almacenamiento_service, version_documento_service

documentos_bp = Blueprint("documentos", __name__)


def _serializar(documento):
    return {
        "iddocumento": documento.iddocumento,
        "codigo": documento.codigo,
        "titulo": documento.titulo,
        "descripcion": documento.descripcion,
        "disciplina": documento.disciplina,
        "proyecto": documento.proyecto,
        "idioma": documento.idioma,
        "fecha_creacion": documento.fecha_creacion.isoformat() if documento.fecha_creacion else None,
        "fecha_vigencia": documento.fecha_vigencia.isoformat() if documento.fecha_vigencia else None,
        "estado": documento.estado,
        "idcategoria": documento.idcategoria,
        "idtipo_documento": documento.idtipo_documento,
        "palabras_clave": [p.nombre for p in documento.palabras_clave],
    }


def _datos_documento(datos):
    datos = dict(datos)
    for campo in ("fecha_creacion", "fecha_vigencia"):
        if datos.get(campo):
            datos[campo] = date.fromisoformat(datos[campo])
        elif campo in datos:
            datos[campo] = None
    for campo in ("idcategoria", "idtipo_documento", "estado"):
        if campo in datos:
            datos[campo] = int(datos[campo]) if datos[campo] else None
    return datos


def _registrar_archivo(documento, archivo):
    if not archivo or not archivo.filename:
        return None
    numero_version = f"{len(documento.versiones) + 1}.0"
    version = version_documento_service.crear_version(
        documento.iddocumento,
        {
            "numero_version": numero_version,
            "observaciones": "Archivo cargado desde la ficha documental",
            "fecha_publicacion": date.today(),
            "es_version_vigente": True,
        },
    )
    try:
        return almacenamiento_service.guardar_archivo(archivo, version.idversion_documento)
    except Exception:
        version_documento_service.eliminar_version(version.idversion_documento)
        raise


@documentos_bp.get("/")
def listado():
    documentos = documento_service.listar_documentos(
        termino=request.args.get("q"),
        idcategoria=request.args.get("idcategoria", type=int),
        idtipo_documento=request.args.get("idtipo_documento", type=int),
    )
    if request.accept_mimetypes.best == "text/html":
        return render_template(
            "documentos/listado.html",
            documentos=documentos,
            categorias=categoria_service.listar_categorias(),
            tipos=tipo_documento_service.listar_tipos_documento(),
        )
    return jsonify([_serializar(d) for d in documentos])


@documentos_bp.post("/")
def crear():
    datos = request.get_json(silent=True) or request.form.to_dict()
    documento = None
    try:
        palabras = datos.pop("palabras_clave", [])
        if isinstance(palabras, str):
            palabras = [p.strip() for p in palabras.split(",")]
        documento = documento_service.crear_documento(
            _datos_documento(datos), palabras
        )
        archivo_registrado = _registrar_archivo(documento, request.files.get("archivo"))
        if not request.is_json:
            if archivo_registrado:
                flash("Documento y archivo registrados correctamente.", "success")
            return redirect(url_for("documentos.detalle", iddocumento=documento.iddocumento))
        return jsonify(_serializar(documento)), 201
    except Exception as error:
        db.session.rollback()
        if documento is not None:
            try:
                documento_service.eliminar_documento(documento.iddocumento)
            except Exception:
                db.session.rollback()
        if not request.is_json:
            return render_template(
                "documentos/formulario.html", documento=None,
                categorias=categoria_service.listar_categorias(),
                tipos=tipo_documento_service.listar_tipos_documento(),
                palabras=palabra_clave_service.listar_palabras_clave(), error=str(error),
            ), 400
        return jsonify(error=str(error)), 400


@documentos_bp.get("/<int:iddocumento>")
def detalle(iddocumento):
    documento = documento_service.obtener_documento(iddocumento)
    if documento is None:
        return jsonify(error="Documento no encontrado."), 404
    if request.accept_mimetypes.best == "text/html":
        archivos_disponibles = []
        for version in documento.versiones:
            for archivo in version.archivos:
                if almacenamiento_service.obtener_ruta_archivo(archivo.idarchivo_documento):
                    archivos_disponibles.append((version, archivo))
        return render_template(
            "documentos/detalle.html",
            documento=documento,
            archivos_disponibles=archivos_disponibles,
            tiene_archivos=bool(archivos_disponibles),
        )
    return jsonify(_serializar(documento))


@documentos_bp.get("/nuevo")
def nuevo():
    return render_template(
        "documentos/formulario.html", documento=None,
        categorias=categoria_service.listar_categorias(),
        tipos=tipo_documento_service.listar_tipos_documento(),
        palabras=palabra_clave_service.listar_palabras_clave(), error=None,
    )


@documentos_bp.route("/<int:iddocumento>/editar", methods=["GET", "POST"])
def editar(iddocumento):
    documento = documento_service.obtener_documento(iddocumento)
    if documento is None:
        return jsonify(error="Documento no encontrado."), 404
    opciones = dict(
        documento=documento,
        categorias=categoria_service.listar_categorias(),
        tipos=tipo_documento_service.listar_tipos_documento(),
        palabras=palabra_clave_service.listar_palabras_clave(),
        error=None,
    )
    if request.method == "GET":
        return render_template("documentos/formulario.html", **opciones)
    datos = request.form.to_dict()
    nombres = [item.strip() for item in datos.pop("palabras_clave", "").split(",")]
    try:
        actualizado = documento_service.actualizar_documento(
            iddocumento, _datos_documento(datos), nombres
        )
        archivo_registrado = _registrar_archivo(actualizado, request.files.get("archivo"))
        flash("Documento y nueva versión guardados." if archivo_registrado else "Cambios del documento guardados.", "success")
        return redirect(url_for("documentos.detalle", iddocumento=actualizado.iddocumento))
    except Exception as error:
        db.session.rollback()
        opciones.update(documento=documento, error=str(error))
        return render_template("documentos/formulario.html", **opciones), 400


@documentos_bp.post("/<int:iddocumento>/eliminar")
def eliminar_desde_formulario(iddocumento):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    try:
        if not documento_service.eliminar_documento(iddocumento):
            return jsonify(error="Documento no encontrado."), 404
        flash("Documento y archivos anexos eliminados.", "success")
        return redirect(url_for("documentos.listado"))
    except Exception:
        db.session.rollback()
        flash("No se pudo eliminar el documento. Verifica sus registros relacionados e inténtalo de nuevo.", "error")
        return redirect(url_for("documentos.detalle", iddocumento=iddocumento))


@documentos_bp.route("/<int:iddocumento>", methods=["PUT", "PATCH"])
def actualizar(iddocumento):
    datos = request.get_json(silent=True) or {}
    try:
        palabras = datos.pop("palabras_clave", None)
        if isinstance(palabras, str):
            palabras = [p.strip() for p in palabras.split(",")]
        documento = documento_service.actualizar_documento(
            iddocumento, _datos_documento(datos), palabras
        )
        if documento is None:
            return jsonify(error="Documento no encontrado."), 404
        return jsonify(_serializar(documento))
    except (ValueError, TypeError) as error:
        db.session.rollback()
        return jsonify(error=str(error)), 400


@documentos_bp.delete("/<int:iddocumento>")
def eliminar(iddocumento):
    respuesta = confirmacion_requerida()
    if respuesta is not None:
        return respuesta
    try:
        if not documento_service.eliminar_documento(iddocumento):
            return jsonify(error="Documento no encontrado."), 404
        return "", 204
    except Exception as error:
        db.session.rollback()
        return jsonify(error=f"No se pudo eliminar el documento: {error}"), 409
