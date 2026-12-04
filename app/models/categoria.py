from app.extensions import db


class Categoria(db.Model):
    __tablename__ = "categoria"

    idcategoria = db.Column(db.Integer, primary_key=True, autoincrement=True)
    idcategoriapadre = db.Column(
        db.Integer,
        db.ForeignKey("categoria.idcategoria"),
        nullable=True,
        index=True,
    )
    nombre = db.Column(db.String(100), nullable=True)

    padre = db.relationship(
        "Categoria",
        remote_side=[idcategoria],
        back_populates="subcategorias",
    )
    subcategorias = db.relationship("Categoria", back_populates="padre")
    documentos = db.relationship("Documento", back_populates="categoria")

    def __repr__(self):
        return f"<Categoria {self.nombre!r}>"
