"""Consultas SQL especializadas del repositorio documental."""

from sqlalchemy import text

from app.extensions import db


def documentos_por_categoria_y_tipo():
    """Cuenta documentos por categoría y tipo documental."""
    sql = text("""
        SELECT c.idcategoria, c.nombre AS categoria,
               t.idtipo_documento, t.nombre AS tipo_documento,
               COUNT(d.iddocumento) AS total_documentos
        FROM documento AS d
        LEFT JOIN categoria AS c ON c.idcategoria = d.idcategoria
        LEFT JOIN tipo_documento AS t ON t.idtipo_documento = d.idtipo_documento
        GROUP BY c.idcategoria, c.nombre, t.idtipo_documento, t.nombre
        ORDER BY c.nombre, t.nombre
    """)
    return db.session.execute(sql).mappings().all()


def versiones_vigentes_con_archivos():
    """Lista versiones vigentes y archivos asociados, si existen."""
    sql = text("""
        SELECT d.iddocumento, d.codigo, d.titulo,
               v.idversion_documento, v.numero_version, v.fecha_publicacion,
               a.idarchivo_documento, a.nombre_archivo, a.formato
        FROM documento AS d
        JOIN version_documento AS v ON v.iddocumento = d.iddocumento
        LEFT JOIN archivo_documento AS a
            ON a.idversion_documento = v.idversion_documento
        WHERE v.es_vesrion_vigente = 1
        ORDER BY d.titulo, a.nombre_archivo
    """)
    return db.session.execute(sql).mappings().all()


def documentos_sin_version_vigente():
    """Encuentra documentos que aún no tienen una versión vigente asociada."""
    sql = text("""
        SELECT d.iddocumento, d.codigo, d.titulo, d.estado
        FROM documento AS d
        LEFT JOIN version_documento AS v
            ON v.iddocumento = d.iddocumento
            AND v.es_vesrion_vigente = 1
        WHERE v.idversion_documento IS NULL
        ORDER BY d.titulo
    """)
    return db.session.execute(sql).mappings().all()


def arbol_documentos_por_tipo():
    """Devuelve tipos como carpetas y sus documentos como elementos hijos."""
    sql = text("""
        SELECT t.idtipo_documento, t.nombre AS tipo_documento,
               d.iddocumento, d.codigo, d.titulo, d.disciplina, d.proyecto
        FROM tipo_documento AS t
        LEFT JOIN documento AS d ON d.idtipo_documento = t.idtipo_documento
        UNION ALL
        SELECT NULL AS idtipo_documento, 'Sin tipo documental' AS tipo_documento,
               d.iddocumento, d.codigo, d.titulo, d.disciplina, d.proyecto
        FROM documento AS d
        WHERE d.idtipo_documento IS NULL
        ORDER BY tipo_documento, titulo
    """)
    return db.session.execute(sql).mappings().all()


def arbol_categorias_con_documentos():
    """Devuelve categorías jerárquicas y documentos como elementos hoja."""
    sql = text("""
        SELECT c.idcategoria, c.idcategoriapadre,
               c.nombre AS categoria, d.iddocumento,
               d.codigo, d.titulo, d.disciplina, d.proyecto
        FROM categoria AS c
        LEFT JOIN documento AS d ON d.idcategoria = c.idcategoria
        UNION ALL
        SELECT NULL AS idcategoria, NULL AS idcategoriapadre,
               'Sin categoría' AS categoria, d.iddocumento,
               d.codigo, d.titulo, d.disciplina, d.proyecto
        FROM documento AS d
        WHERE d.idcategoria IS NULL
        ORDER BY categoria, titulo
    """)
    return db.session.execute(sql).mappings().all()
