from app.extensions import db


class VersionDocumento(db.Model):
    __tablename__ = "version_documento"

    idversion_documento = db.Column(db.Integer, primary_key=True, autoincrement=True)
    iddocumento = db.Column(
        db.Integer, db.ForeignKey("documento.iddocumento"), nullable=True, index=True
    )
    numero_version = db.Column(db.String(45), nullable=True)
    observaciones = db.Column(db.String(45), nullable=True)
    fecha_publicacion = db.Column(db.Date, nullable=True)
    es_version_vigente = db.Column(
        "es_vesrion_vigente", db.SmallInteger, nullable=True
    )

    documento = db.relationship("Documento", back_populates="versiones")
    archivos = db.relationship("ArchivoDocumento", back_populates="version_documento")

    def __repr__(self):
        return f"<VersionDocumento {self.numero_version!r}>"
