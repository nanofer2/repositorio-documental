"""Modelos SQLAlchemy del repositorio documental."""

from app.models.archivo_documento import ArchivoDocumento
from app.models.categoria import Categoria
from app.models.documento import Documento, documento_palabra_clave
from app.models.documento_relacion import DocumentoRelacion
from app.models.palabra_clave import PalabraClave
from app.models.tipo_documento import TipoDocumento
from app.models.version_documento import VersionDocumento

__all__ = [
    "ArchivoDocumento",
    "Categoria",
    "Documento",
    "DocumentoRelacion",
    "PalabraClave",
    "TipoDocumento",
    "VersionDocumento",
    "documento_palabra_clave",
]
