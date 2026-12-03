from flask import Blueprint, render_template

# Definición del Blueprint
documentos_bp = Blueprint(
    "documentos",
    __name__
)


@documentos_bp.route("/")
def listado():

    return render_template(
        "documentos/listado.html"
    )