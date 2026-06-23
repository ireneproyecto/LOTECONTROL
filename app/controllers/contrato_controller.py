from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from datetime import datetime

from database import db

from app.models.contrato_model import Contrato
from app.models.venta_model import Venta


def registrar_contrato():

    if request.method == "POST":

        id_venta = request.form["id_venta"]

        cantidad = Contrato.query.count() + 1

        fecha = datetime.now().strftime("%Y%m%d")

        numero_contrato = f"CONT-{fecha}-{cantidad:03d}"

        nuevo_contrato = Contrato(
            id_venta=id_venta, numero_contrato=numero_contrato, id_usuario_creacion=1
        )

        db.session.add(nuevo_contrato)

        db.session.commit()

        return redirect(url_for("listar_contratos_view"))

    ventas = Venta.query.all()

    return render_template("contrato/registrar_contrato.html", ventas=ventas)


def listar_contratos():

    contratos = Contrato.query.all()

    return render_template("contrato/listar_contratos.html", contratos=contratos)


def editar_contrato(id_contrato):

    contrato = Contrato.query.get_or_404(id_contrato)

    if request.method == "POST":

        contrato.estado = request.form["estado"]

        db.session.commit()

        return redirect(url_for("listar_contratos_view"))

    return render_template("contrato/editar_contrato.html", contrato=contrato)
