from database import db
from flask_login import UserMixin


class Usuario(UserMixin, db.Model):

    __tablename__ = "usuarios"

    id_usuario = db.Column(db.Integer, primary_key=True)

    usuario = db.Column(db.String(50), unique=True, nullable=False)

    password = db.Column(db.String(255), nullable=False)

    nombre = db.Column(db.String(100), nullable=False)

    apellido = db.Column(db.String(100), nullable=False)

    correo = db.Column(db.String(100), unique=True, nullable=False)

    telefono = db.Column(db.String(20))

    rol = db.Column(db.String(20), nullable=False)

    estado = db.Column(db.String(20), nullable=False)

    fecha_creacion = db.Column(db.DateTime)

    ultimo_acceso = db.Column(db.DateTime)

    def get_id(self):
        return str(self.id_usuario)

    def __repr__(self):
        return f"<Usuario {self.usuario}>"
