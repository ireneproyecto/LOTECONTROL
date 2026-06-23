from database import db
from datetime import datetime


class Contrato(db.Model):

    __tablename__ = "contratos"

    id_contrato = db.Column(db.Integer, primary_key=True)

    id_venta = db.Column(
        db.Integer, db.ForeignKey("ventas.id_venta"), nullable=False, unique=True
    )

    numero_contrato = db.Column(db.String(50), nullable=False)

    id_usuario_creacion = db.Column(
        db.Integer, db.ForeignKey("usuarios.id_usuario"), nullable=False
    )

    fecha_generacion = db.Column(db.DateTime, default=datetime.now)

    estado = db.Column(db.String(20), default="Vigente")

    def __repr__(self):

        return f"<Contrato {self.numero_contrato}>"
