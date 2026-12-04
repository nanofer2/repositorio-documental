from flask import Flask, redirect, url_for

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

    from app.routes.documentos import documentos_bp

    app.register_blueprint(
        documentos_bp,
        url_prefix="/documentos"
    )

    @app.route("/")
    def index():
        return redirect(
            url_for("documentos.listado")
        )

    return app
