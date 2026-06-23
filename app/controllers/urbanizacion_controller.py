from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from database import db
from app.models.urbanizacion_model import Urbanizacion


def registrar_urbanizacion():

    if request.method == "POST":

        urbanizacion = Urbanizacion(
            nombre=request.form["nombre"],
            ubicacion=request.form["ubicacion"],
            descripcion=request.form["descripcion"],
        )

        db.session.add(urbanizacion)
        db.session.commit()

        return redirect(url_for("registrar_urbanizacion_view"))

    return render_template("urbanizacion/registrar_urbanizacion.html")


def listar_urbanizaciones():

    urbanizaciones = Urbanizacion.query.all()

    return render_template(
        "urbanizacion/listar_urbanizaciones.html", urbanizaciones=urbanizaciones
    )


def editar_urbanizacion(id_urbanizacion):

    urbanizacion = Urbanizacion.query.get_or_404(id_urbanizacion)

    if request.method == "POST":

        urbanizacion.nombre = request.form["nombre"]
        urbanizacion.ubicacion = request.form["ubicacion"]
        urbanizacion.descripcion = request.form["descripcion"]

        db.session.commit()

        return redirect(url_for("listar_urbanizaciones_view"))

    return render_template(
        "urbanizacion/editar_urbanizacion.html", urbanizacion=urbanizacion
    )


def desactivar_urbanizacion(id_urbanizacion):

    urbanizacion = Urbanizacion.query.get_or_404(id_urbanizacion)

    urbanizacion.estado = "Inactivo"

    db.session.commit()

    return redirect(url_for("listar_urbanizaciones_view"))
