from database import db
from datetime import datetime


class Urbanizacion(db.Model):

    __tablename__ = "urbanizaciones"

    id_urbanizacion = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(150), nullable=False)

    ubicacion = db.Column(db.String(255), nullable=False)

    descripcion = db.Column(db.Text)

    fecha_registro = db.Column(db.DateTime, default=datetime.now)

    estado = db.Column(db.String(20), default="Activo")

    def __repr__(self):
        return f"<Urbanizacion {self.nombre}>"
