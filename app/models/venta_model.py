from database import db
from datetime import datetime


class Venta(db.Model):

    __tablename__ = "ventas"

    id_venta = db.Column(db.Integer, primary_key=True)

    id_cliente = db.Column(
        db.Integer, db.ForeignKey("clientes.id_cliente"), nullable=False
    )

    id_lote = db.Column(
        db.Integer, db.ForeignKey("lotes.id_lote"), nullable=False, unique=True
    )

    id_usuario_registro = db.Column(
        db.Integer, db.ForeignKey("usuarios.id_usuario"), nullable=False
    )

    fecha_venta = db.Column(db.DateTime, default=datetime.now)

    precio_acordado = db.Column(db.Float, nullable=False)

    cuota_inicial = db.Column(db.Float, default=0)

    saldo_pendiente = db.Column(db.Float, nullable=False)

    cantidad_cuotas = db.Column(db.Integer, nullable=False)

    monto_cuota = db.Column(db.Float, nullable=False)

    estado = db.Column(db.String(20), default="Activo")

    def __repr__(self):

        return f"<Venta {self.id_venta}>"
