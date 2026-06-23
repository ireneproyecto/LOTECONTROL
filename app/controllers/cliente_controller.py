from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from flask_login import current_user

from database import db
from app.models.cliente_model import Cliente


def registrar_cliente():

    if request.method == "POST":

        cliente = Cliente(
            id_usuario_registro=current_user.id_usuario,
            nombre=request.form["nombre"],
            apellido_paterno=request.form["apellido_paterno"],
            apellido_materno=request.form["apellido_materno"],
            ci=request.form["ci"],
            telefono=request.form["telefono"],
            correo=request.form["correo"],
            direccion=request.form["direccion"],
            ocupacion=request.form["ocupacion"],
        )

        db.session.add(cliente)
        db.session.commit()

        return redirect(url_for("registrar_cliente_view"))

    return render_template("cliente/registrar_cliente.html")


def listar_clientes():

    clientes = Cliente.query.all()

    return render_template("cliente/listar_clientes.html", clientes=clientes)


def editar_cliente(id_cliente):

    cliente = Cliente.query.get_or_404(id_cliente)

    if request.method == "POST":

        cliente.nombre = request.form["nombre"]
        cliente.apellido_paterno = request.form["apellido_paterno"]
        cliente.apellido_materno = request.form["apellido_materno"]
        cliente.ci = request.form["ci"]
        cliente.telefono = request.form["telefono"]
        cliente.correo = request.form["correo"]
        cliente.direccion = request.form["direccion"]
        cliente.ocupacion = request.form["ocupacion"]

        db.session.commit()

        return redirect(url_for("listar_clientes_view"))

    return render_template("cliente/editar_cliente.html", cliente=cliente)


def desactivar_cliente(id_cliente):

    cliente = Cliente.query.get_or_404(id_cliente)

    cliente.estado = "Inactivo"

    db.session.commit()

    return redirect(url_for("listar_clientes_view"))
