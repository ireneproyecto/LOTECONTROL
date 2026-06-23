from datetime import datetime

from run import app
from database import db
from app.models.usuario_model import Usuario
from app.utils.security import bcrypt

with app.app_context():

    password_hash = bcrypt.generate_password_hash("123456").decode("utf-8")

    admin = Usuario(
        usuario="admin",
        password=password_hash,
        nombre="Administrador",
        apellido="Sistema",
        correo="admin@lotecontrol.com",
        telefono="77777777",
        rol="Administrador",
        estado="Activo",
        fecha_creacion=datetime.now(),
    )

    db.session.add(admin)
    db.session.commit()

    print("Usuario administrador creado correctamente")
