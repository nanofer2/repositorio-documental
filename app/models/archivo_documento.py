from app.extensions import db


class ArchivoDocumento(db.Model):
    __tablename__ = "archivo_documento"

    idarchivo_documento = db.Column(db.Integer, primary_key=True, autoincrement=True)
    idversion_documento = db.Column(
        db.Integer,
        db.ForeignKey("version_documento.idversion_documento"),
        nullable=True,
        index=True,
    )
    nombre_archivo = db.Column(db.String(45), nullable=True)
    formato = db.Column(db.String(45), nullable=True)
    tamanio = db.Column(db.String(45), nullable=True)
    ubicacion = db.Column(db.String(45), nullable=True)
    checksum = db.Column(db.String(45), nullable=True)

    version_documento = db.relationship("VersionDocumento", back_populates="archivos")

    def __repr__(self):
        return f"<ArchivoDocumento {self.nombre_archivo!r}>"
