from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from datetime import datetime


from database import db

from app.models.comprobante_model import ComprobantePago
from app.models.pago_model import Pago


def registrar_comprobante():

    if request.method == "POST":

        id_pago = request.form["id_pago"]

        pago = Pago.query.get(id_pago)

        if pago.metodo_pago == "QR":

            prefijo = "QR"

        elif pago.metodo_pago == "Efectivo":

            prefijo = "EFE"

        else:

            prefijo = "DEP"

        cantidad = ComprobantePago.query.count() + 1

        fecha = datetime.now().strftime("%Y%m%d")

        codigo = f"{prefijo}-{fecha}-{cantidad:03d}"

        nuevo_comprobante = ComprobantePago(id_pago=id_pago, codigo_comprobante=codigo)

        db.session.add(nuevo_comprobante)

        db.session.commit()

        return redirect(url_for("listar_comprobantes_view"))

    pagos = Pago.query.all()

    return render_template("comprobante/registrar_comprobante.html", pagos=pagos)


def listar_comprobantes():

    comprobantes = ComprobantePago.query.all()

    return render_template(
        "comprobante/listar_comprobantes.html", comprobantes=comprobantes
    )


def editar_comprobante(id_comprobante):

    comprobante = (
        ComprobantePago.query.get_or_404(
            id_comprobante
        )
    )

    if request.method == "POST":

        comprobante.estado_validacion = (
            request.form[
                "estado_validacion"
            ]
        )

        db.session.commit()

        return redirect(
            url_for(
                "listar_comprobantes_view"
            )
        )

    return render_template(
        "comprobante/editar_comprobante.html",
        comprobante=comprobante
    )
