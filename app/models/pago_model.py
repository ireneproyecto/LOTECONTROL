from database import db
from datetime import datetime


class Pago(db.Model):

    __tablename__ = "pagos"

    id_pago = db.Column(
        db.Integer,
        primary_key=True
    )

    id_venta = db.Column(
        db.Integer,
        db.ForeignKey(
            "ventas.id_venta"
        ),
        nullable=False
    )

    fecha_pago = db.Column(
        db.DateTime,
        default=datetime.now
    )

    monto = db.Column(
        db.Float,
        nullable=False
    )

    metodo_pago = db.Column(
        db.String(50),
        nullable=False
    )

    numero_transaccion = db.Column(
        db.String(100)
    )

    observacion = db.Column(
        db.Text
    )

    registrado_por = db.Column(
        db.Integer,
        db.ForeignKey(
            "usuarios.id_usuario"
        ),
        nullable=False
    )

    estado = db.Column(
        db.String(20),
        default='Activo'
    )

    def __repr__(self):

        return f"<Pago {self.id_pago}>"
    
    
    
    
    
    
    
    