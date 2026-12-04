from app.extensions import db


class DocumentoRelacion(db.Model):
    __tablename__ = "documento_relacion"

    iddocumento_relacion = db.Column(
        db.Integer, primary_key=True, autoincrement=True
    )
    iddocumento_origen = db.Column(
        db.Integer,
        db.ForeignKey("documento.iddocumento"),
        nullable=True,
        index=True,
    )
    iddocumento_destino = db.Column(
        db.Integer,
        db.ForeignKey("documento.iddocumento"),
        nullable=True,
        index=True,
    )
    tipo_relacion = db.Column(db.String(100), nullable=True)

    documento_origen = db.relationship(
        "Documento",
        foreign_keys=[iddocumento_origen],
        back_populates="relaciones_origen",
    )
    documento_destino = db.relationship(
        "Documento",
        foreign_keys=[iddocumento_destino],
        back_populates="relaciones_destino",
    )

    def __repr__(self):
        return f"<DocumentoRelacion {self.iddocumento_origen} -> {self.iddocumento_destino}>"
