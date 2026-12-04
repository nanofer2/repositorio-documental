from app.extensions import db


class PalabraClave(db.Model):
    __tablename__ = "palabra_clave"

    idpalabra_clave = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(100), nullable=True, unique=True)

    documentos = db.relationship(
        "Documento",
        secondary="documento_palabra_clave",
        back_populates="palabras_clave",
    )

    def __repr__(self):
        return f"<PalabraClave {self.nombre!r}>"
