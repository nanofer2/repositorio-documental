"""Operaciones de negocio para documentos del repositorio."""

from sqlalchemy import or_

from app.extensions import db
from app.models import (
    ArchivoDocumento,
    Categoria,
    Documento,
    DocumentoRelacion,
    PalabraClave,
    TipoDocumento,
    VersionDocumento,
)
from app.services.almacenamiento_service import obtener_ruta_archivo


def listar_documentos(termino=None, idcategoria=None, idtipo_documento=None):
    """Lista documentos y permite filtrar por texto, categoría o tipo."""
    consulta = Documento.query

    if termino:
        patron = f"%{termino.strip()}%"
        consulta = consulta.filter(
            or_(
                Documento.titulo.ilike(patron),
                Documento.codigo.ilike(patron),
                Documento.descripcion.ilike(patron),
                Documento.disciplina.ilike(patron),
                Documento.proyecto.ilike(patron),
            )
        )
    if idcategoria is not None:
        consulta = consulta.filter_by(idcategoria=idcategoria)
    if idtipo_documento is not None:
        consulta = consulta.filter_by(idtipo_documento=idtipo_documento)

    return consulta.order_by(Documento.titulo).all()


def obtener_documento(iddocumento):
    """Obtiene un documento por su clave primaria o devuelve None."""
    return db.session.get(Documento, iddocumento)


def crear_documento(datos, nombres_palabras_clave=None):
    """Crea un documento y asocia palabras clave existentes o nuevas.

    `datos` recibe campos del modelo Documento, por ejemplo `titulo`,
    `codigo`, `idcategoria` e `idtipo_documento`.
    """
    campos = {
        "codigo", "titulo", "descripcion", "disciplina", "proyecto",
        "idioma", "fecha_creacion", "fecha_vigencia", "estado",
        "idcategoria", "idtipo_documento",
    }
    documento = Documento(**{k: v for k, v in datos.items() if k in campos})

    if documento.idcategoria is not None and db.session.get(Categoria, documento.idcategoria) is None:
        raise ValueError("La categoría indicada no existe.")
    if (
        documento.idtipo_documento is not None
        and db.session.get(TipoDocumento, documento.idtipo_documento) is None
    ):
        raise ValueError("El tipo de documento indicado no existe.")

    documento.palabras_clave = _obtener_o_crear_palabras_clave(nombres_palabras_clave)
    db.session.add(documento)
    db.session.commit()
    return documento


def actualizar_documento(iddocumento, datos, nombres_palabras_clave=None):
    """Actualiza campos permitidos; si se pasan palabras clave, reemplaza la lista."""
    documento = obtener_documento(iddocumento)
    if documento is None:
        return None

    campos = {
        "codigo", "titulo", "descripcion", "disciplina", "proyecto",
        "idioma", "fecha_creacion", "fecha_vigencia", "estado",
        "idcategoria", "idtipo_documento",
    }
    for campo in campos.intersection(datos):
        setattr(documento, campo, datos[campo])

    if documento.idcategoria is not None and db.session.get(Categoria, documento.idcategoria) is None:
        raise ValueError("La categoría indicada no existe.")
    if (
        documento.idtipo_documento is not None
        and db.session.get(TipoDocumento, documento.idtipo_documento) is None
    ):
        raise ValueError("El tipo de documento indicado no existe.")
    if nombres_palabras_clave is not None:
        documento.palabras_clave = _obtener_o_crear_palabras_clave(nombres_palabras_clave)

    db.session.commit()
    return documento


def eliminar_documento(iddocumento):
    """Elimina el documento, sus versiones/metadatos y sus archivos físicos."""
    documento = obtener_documento(iddocumento)
    if documento is None:
        return False

    versiones = VersionDocumento.query.filter_by(iddocumento=iddocumento).all()
    version_ids = [version.idversion_documento for version in versiones]
    archivos = (
        ArchivoDocumento.query.filter(
            ArchivoDocumento.idversion_documento.in_(version_ids)
        ).all()
        if version_ids else []
    )
    rutas_archivos = [
        ruta for archivo in archivos
        if (ruta := obtener_ruta_archivo(archivo.idarchivo_documento)) is not None
    ]

    DocumentoRelacion.query.filter(
        or_(
            DocumentoRelacion.iddocumento_origen == iddocumento,
            DocumentoRelacion.iddocumento_destino == iddocumento,
        )
    ).delete(synchronize_session=False)
    for archivo in archivos:
        db.session.delete(archivo)
    for version in versiones:
        db.session.delete(version)
    db.session.delete(documento)
    db.session.commit()

    for ruta in rutas_archivos:
        ruta.unlink(missing_ok=True)
    return True


def _obtener_o_crear_palabras_clave(nombres):
    palabras = []
    for nombre in nombres or []:
        nombre = nombre.strip()
        if not nombre:
            continue
        palabra = PalabraClave.query.filter_by(nombre=nombre).first()
        if palabra is None:
            palabra = PalabraClave(nombre=nombre)
            db.session.add(palabra)
        palabras.append(palabra)
    return palabras
