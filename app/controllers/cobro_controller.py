from flask import render_template, request

from app.models.cliente_model import Cliente
from app.models.venta_model import Venta
from app.models.cuota_model import Cuota



def cobros():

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

                id_cliente=cliente.id_cliente,

                estado="Activo"

            ).all()



            for venta in ventas:


                venta.cuotas = Cuota.query.filter_by(

                    id_venta=venta.id_venta

                ).order_by(

                    Cuota.numero_cuota

                ).all()



    return render_template(

        "cobro/cobros.html",

        cliente=cliente,

        ventas=ventas

    )