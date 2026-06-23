from database import db


class Cuota(db.Model):

    __tablename__ = "cuotas"

    id_cuota = db.Column(db.Integer, primary_key=True)

    id_venta = db.Column(db.Integer, db.ForeignKey("ventas.id_venta"), nullable=False)

    numero_cuota = db.Column(db.Integer, nullable=False)

    fecha_vencimiento = db.Column(db.Date, nullable=False)

    monto = db.Column(db.Float, nullable=False)

    estado = db.Column(db.String(20), default="Pendiente")

    monto_pagado = db.Column(
        db.Float,
        default=0
    )

    saldo_cuota = db.Column(
        db.Float,
        default=0
    )
    
    
    def __repr__(self):

        return f"<Cuota {self.numero_cuota}>"
