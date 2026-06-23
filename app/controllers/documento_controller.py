from flask import render_template, request

from app.models.cliente_model import Cliente
from app.models.venta_model import Venta
from app.models.urbanizacion_model import Urbanizacion
from app.models.lote_model import Lote
from app.models.urbanizacion_model import Urbanizacion
from app.models.cliente_model import Cliente
from app.models.venta_model import Venta
from app.models.lote_model import Lote
from app.models.pago_model import Pago





def documento():

    return render_template(
        "documentos/documentos.html"
    )


def buscar_estado_cuenta():

    cliente = None
    ventas = []


    if request.method == "POST":

        buscar = request.form["buscar"]


        cliente = Cliente.query.filter(
            (Cliente.nombre.ilike(f"%{buscar}%")) |
            (Cliente.ci.ilike(f"%{buscar}%"))
        ).first()


        if cliente:

            ventas = Venta.query.filter_by(
                id_cliente=cliente.id_cliente
            ).all()


    return render_template(
        "documentos/buscar_estado_cuenta.html",
        cliente=cliente,
        ventas=ventas
    )
    

def historial_urbanizaciones():

    urbanizaciones = Urbanizacion.query.order_by(
        Urbanizacion.fecha_registro.desc()
    ).all()


    return render_template(
        "documentos/historial_urbanizaciones.html",
        urbanizaciones=urbanizaciones
    )


def historial_lotes():

    lotes = Lote.query.order_by(
        Lote.fecha_registro.desc()
    ).all()


    datos = []


    for lote in lotes:

        urbanizacion = Urbanizacion.query.get(
            lote.id_urbanizacion
        )


        datos.append({
            "lote": lote,
            "urbanizacion": urbanizacion
        })


    return render_template(
        "documentos/historial_lotes.html",
        datos=datos
    )
    

def historial_clientes():

    clientes = Cliente.query.order_by(
        Cliente.fecha_registro.desc()
    ).all()


    return render_template(
        "documentos/historial_clientes.html",
        clientes=clientes
    )
    
    
def historial_ventas():

    ventas = Venta.query.order_by(
        Venta.fecha_venta.desc()
    ).all()


    datos = []


    for venta in ventas:


        cliente = Cliente.query.get(
            venta.id_cliente
        )


        lote = Lote.query.get(
            venta.id_lote
        )


        datos.append({

            "venta": venta,

            "cliente": cliente,

            "lote": lote

        })


    return render_template(

        "documentos/historial_ventas.html",

        datos=datos

    )

def historial_pagos():

    pagos = Pago.query.order_by(
        Pago.fecha_pago.desc()
    ).all()


    datos = []


    for pago in pagos:


        venta = Venta.query.get(
            pago.id_venta
        )


        cliente = Cliente.query.get(
            venta.id_cliente
        )


        datos.append({

            "pago": pago,

            "venta": venta,

            "cliente": cliente

        })


    return render_template(

        "documentos/historial_pagos.html",

        datos=datos

    )
    




