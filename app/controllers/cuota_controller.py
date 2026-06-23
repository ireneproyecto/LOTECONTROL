from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from database import db

from app.models.cuota_model import Cuota


def listar_cuotas():

    cuotas = Cuota.query.all()

    return render_template("cuota/listar_cuotas.html", cuotas=cuotas)


def editar_cuota(id_cuota):

    cuota = Cuota.query.get_or_404(id_cuota)

    if request.method == "POST":

        cuota.estado = request.form["estado"]

        db.session.commit()

        return redirect(url_for("listar_cuotas_view"))

    return render_template("cuota/editar_cuota.html", cuota=cuota)
