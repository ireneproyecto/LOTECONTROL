from database import db
from datetime import datetime


class Cliente(db.Model):

    __tablename__ = "clientes"

    id_cliente = db.Column(db.Integer, primary_key=True)

    id_usuario_registro = db.Column(
        db.Integer, db.ForeignKey("usuarios.id_usuario"), nullable=False
    )

    nombre = db.Column(db.String(100), nullable=False)

    apellido_paterno = db.Column(db.String(100), nullable=False)

    apellido_materno = db.Column(db.String(100), nullable=False)

    ci = db.Column(db.String(20), unique=True, nullable=False)

    fecha_nacimiento = db.Column(db.Date)

    telefono = db.Column(db.String(20))

    correo = db.Column(db.String(100))

    direccion = db.Column(db.String(255))

    ocupacion = db.Column(db.String(100))

    fecha_registro = db.Column(db.DateTime, default=datetime.now)

    estado = db.Column(db.String(20), default="Activo")

    def __repr__(self):
        return f"<Cliente {self.nombre}>"
