from app.extensions import db


class TipoDocumento(db.Model):
    __tablename__ = "tipo_documento"

    idtipo_documento = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(100), nullable=True)
    descripcion = db.Column(db.String(100), nullable=True)

    documentos = db.relationship("Documento", back_populates="tipo_documento")

    def __repr__(self):
        return f"<TipoDocumento {self.nombre!r}>"
