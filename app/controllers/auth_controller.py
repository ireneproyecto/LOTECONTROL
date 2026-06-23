from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from flask_login import login_user

from app.models.usuario_model import Usuario
from app.utils.security import bcrypt


def login():

    if request.method == "POST":

        usuario = request.form["usuario"]
        password = request.form["password"]

        print("USUARIO:", usuario)
        print("PASSWORD:", password)

        usuario_db = Usuario.query.filter_by(usuario=usuario).first()

        print("USUARIO ENCONTRADO:", usuario_db)

        if usuario_db:

            password_correcto = bcrypt.check_password_hash(
                usuario_db.password, password
            )

            print("PASSWORD CORRECTO:", password_correcto)

            if password_correcto:

                login_user(usuario_db)

                return redirect(url_for("dashboard"))

        return "Usuario o contraseña incorrectos"

    return render_template("auth/login.html")
