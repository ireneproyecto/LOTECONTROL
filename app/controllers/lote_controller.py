from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from database import db

from app.models.lote_model import Lote
from app.models.urbanizacion_model import Urbanizacion


def registrar_lote():

    if request.method == "POST":

        nuevo_lote = Lote(
            id_urbanizacion=request.form["id_urbanizacion"],
            numero_lote=request.form["numero_lote"],
            manzano=request.form["manzano"],
            superficie=request.form["superficie"],
            precio=request.form["precio"],
        )

        db.session.add(nuevo_lote)

        db.session.commit()

        return redirect(url_for("listar_lotes_view"))

    urbanizaciones = Urbanizacion.query.filter_by(estado="Activo").all()

    return render_template("lote/registrar_lote.html", urbanizaciones=urbanizaciones)


def listar_lotes():

    lotes = Lote.query.all()

    return render_template("lote/listar_lotes.html", lotes=lotes)

def editar_lote(id_lote):

    lote = Lote.query.get_or_404(id_lote)

    if lote.estado != "Disponible":

        return (
            "No se puede editar un lote "
            "vendido o cancelado."
        )

    if request.method == "POST":

        lote.numero_lote = request.form["numero_lote"]

        lote.manzano = request.form["manzano"]

        lote.superficie = request.form["superficie"]

        lote.precio = request.form["precio"]

        db.session.commit()

        return redirect(
            url_for(
                "listar_lotes_view"
            )
        )

    return render_template(
        "lote/editar_lote.html",
        lote=lote
    )



def desactivar_lote(id_lote):

    lote = Lote.query.get_or_404(id_lote)

    lote.estado = "Inactivo"

    db.session.commit()

    return redirect(url_for("listar_lotes_view"))
