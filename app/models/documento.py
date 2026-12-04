from app.extensions import db


documento_palabra_clave = db.Table(
    "documento_palabra_clave",
    db.Column(
        "iddocumento",
        db.Integer,
        db.ForeignKey("documento.iddocumento"),
        nullable=True,
        index=True,
    ),
    db.Column(
        "idpalabra_clave",
        db.Integer,
        db.ForeignKey("palabra_clave.idpalabra_clave"),
        nullable=True,
        index=True,
    ),
)


class Documento(db.Model):
    __tablename__ = "documento"

    iddocumento = db.Column(db.Integer, primary_key=True, autoincrement=True)
    idtipo_documento = db.Column(
        db.Integer, db.ForeignKey("tipo_documento.idtipo_documento"), nullable=True, index=True
    )
    idcategoria = db.Column(
        db.Integer, db.ForeignKey("categoria.idcategoria"), nullable=True, index=True
    )
    codigo = db.Column(db.String(100), nullable=True)
    titulo = db.Column(db.String(100), nullable=True)
    descripcion = db.Column(db.String(100), nullable=True)
    disciplina = db.Column(db.String(100), nullable=True)
    proyecto = db.Column(db.String(100), nullable=True)
    idioma = db.Column(db.String(100), nullable=True)
    fecha_creacion = db.Column(db.Date, nullable=True)
    fecha_vigencia = db.Column(db.Date, nullable=True)
    estado = db.Column(db.SmallInteger, nullable=True)

    tipo_documento = db.relationship("TipoDocumento", back_populates="documentos")
    categoria = db.relationship("Categoria", back_populates="documentos")
    palabras_clave = db.relationship(
        "PalabraClave",
        secondary=documento_palabra_clave,
        back_populates="documentos",
    )
    versiones = db.relationship("VersionDocumento", back_populates="documento")
    relaciones_origen = db.relationship(
        "DocumentoRelacion",
        foreign_keys="DocumentoRelacion.iddocumento_origen",
        back_populates="documento_origen",
    )
    relaciones_destino = db.relationship(
        "DocumentoRelacion",
        foreign_keys="DocumentoRelacion.iddocumento_destino",
        back_populates="documento_destino",
    )

    def __repr__(self):
        return f"<Documento {self.iddocumento}: {self.titulo!r}>"
