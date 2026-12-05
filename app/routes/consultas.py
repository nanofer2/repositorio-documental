from flask import Blueprint, jsonify, render_template, request

from app.services import consulta_service

consultas_bp = Blueprint("consultas", __name__)


def _json_safe(rows):
    return [
        {key: value.isoformat() if hasattr(value, "isoformat") else value for key, value in row.items()}
        for row in rows
    ]


def _mostrar_resultado(titulo, descripcion, filas, columnas):
    filas = _json_safe(filas)
    if request.accept_mimetypes.best == "text/html":
        return render_template("consultas/resultado.html", titulo=titulo,
                               descripcion=descripcion, filas=filas, columnas=columnas)
    return jsonify(filas)


@consultas_bp.get("/")
def inicio():
    if request.accept_mimetypes.best == "text/html":
        return render_template("consultas/inicio.html")
    return jsonify({
        "consultas": [
            "documentos-por-categoria-y-tipo",
            "versiones-vigentes",
            "documentos-sin-version-vigente",
            "arbol-documentos-por-tipo",
            "arbol-categorias-con-documentos",
        ]
    })


@consultas_bp.get("/documentos-por-categoria-y-tipo")
def documentos_por_categoria_y_tipo():
    return _mostrar_resultado(
        "Documentos por categoría y tipo",
        "Distribución de documentos registrados según su categoría y tipo documental.",
        consulta_service.documentos_por_categoria_y_tipo(),
        [("categoria", "Categoría"), ("tipo_documento", "Tipo documental"),
         ("total_documentos", "Documentos")],
    )


@consultas_bp.get("/versiones-vigentes")
def versiones_vigentes():
    return _mostrar_resultado(
        "Versiones vigentes",
        "Versiones marcadas como vigentes y archivos asociados a cada una.",
        consulta_service.versiones_vigentes_con_archivos(),
        [("codigo", "Código"), ("titulo", "Documento"),
         ("numero_version", "Versión"), ("fecha_publicacion", "Publicación"),
         ("nombre_archivo", "Archivo"), ("formato", "Formato")],
    )


@consultas_bp.get("/documentos-sin-version-vigente")
def documentos_sin_version_vigente():
    return _mostrar_resultado(
        "Documentos sin versión vigente",
        "Documentos que todavía no tienen una versión vigente asociada.",
        consulta_service.documentos_sin_version_vigente(),
        [("codigo", "Código"), ("titulo", "Documento"), ("estado", "Estado")],
    )


@consultas_bp.get("/arbol-documentos-por-tipo")
def arbol_documentos_por_tipo():
    filas = consulta_service.arbol_documentos_por_tipo()
    if request.accept_mimetypes.best != "text/html":
        return jsonify(_json_safe(filas))

    grupos = {}
    for fila in filas:
        idtipo = fila["idtipo_documento"]
        llave = idtipo if idtipo is not None else "sin-tipo"
        grupo = grupos.setdefault(llave, {
            "idtipo_documento": idtipo,
            "nombre": fila["tipo_documento"] or "Sin tipo documental",
            "documentos": [],
        })
        if fila["iddocumento"] is not None:
            grupo["documentos"].append({
                "iddocumento": fila["iddocumento"],
                "codigo": fila["codigo"],
                "titulo": fila["titulo"],
                "disciplina": fila["disciplina"],
                "proyecto": fila["proyecto"],
            })
    return render_template("consultas/arbol_documentos.html", grupos=list(grupos.values()))


@consultas_bp.get("/arbol-categorias")
def arbol_categorias():
    filas = consulta_service.arbol_categorias_con_documentos()
    if request.accept_mimetypes.best != "text/html":
        return jsonify(_json_safe(filas))

    nodos = {}
    sin_categoria = None
    for fila in filas:
        categoria_id = fila["idcategoria"]
        if categoria_id is None:
            if sin_categoria is None:
                sin_categoria = {
                    "idcategoria": None,
                    "padre_id": None,
                    "nombre": "Sin categoría",
                    "documentos": [],
                    "hijos": [],
                }
            nodo = sin_categoria
        else:
            nodo = nodos.setdefault(categoria_id, {
                "idcategoria": categoria_id,
                "padre_id": fila["idcategoriapadre"],
                "nombre": fila["categoria"] or "Categoría sin nombre",
                "documentos": [],
                "hijos": [],
            })
        if fila["iddocumento"] is not None:
            nodo["documentos"].append({
                "iddocumento": fila["iddocumento"],
                "codigo": fila["codigo"],
                "titulo": fila["titulo"],
                "disciplina": fila["disciplina"],
                "proyecto": fila["proyecto"],
            })

    raices = []
    for nodo in nodos.values():
        padre = nodos.get(nodo["padre_id"])
        if padre is None or padre is nodo:
            raices.append(nodo)
        else:
            padre["hijos"].append(nodo)
    if sin_categoria is not None:
        raices.append(sin_categoria)

    return render_template("consultas/arbol_categorias.html", raices=raices)
