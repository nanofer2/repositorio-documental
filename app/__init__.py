from flask import Flask, flash, jsonify, redirect, render_template, request, url_for
from urllib.parse import urlparse

from config import Config
from app.extensions import db, migrate, csrf


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    # Registra los modelos en la metadata antes de que Flask-Migrate la consulte.
    from app import models  # noqa: F401

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    from app.routes.archivos import archivos_bp
    from app.routes.categorias import categorias_bp
    from app.routes.consultas import consultas_bp
    from app.routes.documentos import documentos_bp
    from app.routes.indicadores import indicadores_bp
    from app.routes.palabras_clave import palabras_clave_bp
    from app.routes.relaciones_documentos import relaciones_bp
    from app.routes.tipos_documento import tipos_documento_bp
    from app.routes.versiones import versiones_bp

    app.register_blueprint(documentos_bp, url_prefix="/documentos")
    app.register_blueprint(indicadores_bp, url_prefix="/indicadores")
    app.register_blueprint(consultas_bp, url_prefix="/consultas")
    app.register_blueprint(categorias_bp, url_prefix="/categorias")
    app.register_blueprint(tipos_documento_bp, url_prefix="/tipos-documento")
    app.register_blueprint(palabras_clave_bp, url_prefix="/palabras-clave")
    app.register_blueprint(versiones_bp, url_prefix="/versiones")
    app.register_blueprint(archivos_bp, url_prefix="/archivos")
    app.register_blueprint(relaciones_bp, url_prefix="/relaciones-documentos")

    @app.errorhandler(413)
    def carga_supera_limite(error):
        mensaje = "El archivo supera el tamaño máximo permitido de 25 MB."
        if request.accept_mimetypes.best == "text/html":
            flash(mensaje, "warning")
            referente = request.referrer
            if referente and urlparse(referente).netloc == request.host:
                return redirect(referente)
            return redirect(url_for("documentos.nuevo"))
        return jsonify(error=mensaje), 413

    @app.route("/")
    def index():
        return render_template("index.html")

    return app
