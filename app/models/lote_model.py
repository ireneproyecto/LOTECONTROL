from database import db
from datetime import datetime


class Lote(db.Model):

    __tablename__ = "lotes"

    id_lote = db.Column(db.Integer, primary_key=True)

    id_urbanizacion = db.Column(
        db.Integer, db.ForeignKey("urbanizaciones.id_urbanizacion"), nullable=False
    )

    numero_lote = db.Column(db.String(20), nullable=False)

    manzano = db.Column(db.String(20))

    superficie = db.Column(db.Float)

    precio = db.Column(db.Float)

    estado = db.Column(db.String(20), default="Disponible")

    fecha_registro = db.Column(db.DateTime, default=datetime.now)

    def __repr__(self):
        return f"<Lote {self.numero_lote}>"
