from database import db

from datetime import datetime

class PagoCuota(db.Model):

    __tablename__ = 'pagos_cuotas'

    id_pago_cuota = db.Column(
        db.Integer,
        primary_key=True
    )

    id_pago = db.Column(
        db.Integer,
        db.ForeignKey(
            'pagos.id_pago'
        ),
        nullable=False
    )

    id_cuota = db.Column(
        db.Integer,
        db.ForeignKey(
            'cuotas.id_cuota'
        ),
        nullable=False
    )

    monto_aplicado = db.Column(
        db.Float,
        nullable=False
    )

    fecha_aplicacion = db.Column(
        db.DateTime,
        default=datetime.now
    )

    estado = db.Column(
        db.String(20),
        default='Activo'
    )

    def __repr__(self):

        return (
            f'<PagoCuota {self.id_pago_cuota}>'
        )
        
        
