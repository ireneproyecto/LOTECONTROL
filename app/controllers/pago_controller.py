from flask import render_template
from flask import request
from flask import redirect
from flask import url_for


from flask_login import current_user

from database import db

from app.models.pago_model import Pago
from app.models.venta_model import Venta
from app.models.cuota_model import Cuota
from app.models.lote_model import Lote
from app.models.pago_cuota_model import PagoCuota
from app.models.comprobante_model import ComprobantePago

def registrar_pago(id_venta):


    venta = Venta.query.get_or_404(
        id_venta
    )



    if request.method == 'POST':


        monto_pago = float(
            request.form['monto']
        )


        if venta.estado == 'Pagada':

            return (
                'ERROR: Esta venta ya fue cancelada'
            )



        if monto_pago > venta.saldo_pendiente:

            return (
                f'ERROR: El saldo pendiente es '
                f'{venta.saldo_pendiente}'
            )



        nuevo_pago = Pago(


            id_venta=venta.id_venta,


            monto=monto_pago,


            metodo_pago=request.form[
                'metodo_pago'
            ],


            observacion=request.form[
                'observacion'
            ],


            registrado_por=current_user.id_usuario

        )


        db.session.add(
            nuevo_pago
        )


        db.session.flush()



        nuevo_pago.numero_transaccion = (

            f"PG-{nuevo_pago.id_pago:06d}"

        )



        comprobante = ComprobantePago(


            id_pago=nuevo_pago.id_pago,


            codigo_comprobante=(

                f"CMP-{nuevo_pago.id_pago:06d}"

            ),


            estado_validacion='Validado'

        )



        db.session.add(
            comprobante
        )



        monto_restante = monto_pago



        cuotas_pendientes = Cuota.query.filter_by(

            id_venta=venta.id_venta,

            estado='Pendiente'

        ).order_by(

            Cuota.numero_cuota

        ).all()




        for cuota in cuotas_pendientes:


            if monto_restante <= 0:

                break



            if monto_restante >= cuota.saldo_cuota:


                monto_aplicado = cuota.saldo_cuota


                cuota.monto_pagado += monto_aplicado


                cuota.saldo_cuota = 0


                cuota.estado = 'Pagada'



                pago_cuota = PagoCuota(

                    id_pago=nuevo_pago.id_pago,

                    id_cuota=cuota.id_cuota,

                    monto_aplicado=monto_aplicado
                )

                db.session.add(
                    pago_cuota
                )

                monto_restante -= monto_aplicado

            else:
                cuota.monto_pagado += monto_restante

                cuota.saldo_cuota -= monto_restante

                pago_cuota = PagoCuota(

                    id_pago=nuevo_pago.id_pago,

                    id_cuota=cuota.id_cuota,

                    monto_aplicado=monto_restante

                )

                db.session.add(
                    pago_cuota
                )

                monto_restante = 0

        venta.saldo_pendiente -= monto_pago
        if venta.saldo_pendiente < 0:

            venta.saldo_pendiente = 0

        if venta.saldo_pendiente == 0:

            venta.estado = 'Pagada'
            lote = Lote.query.get(
                venta.id_lote
            )
            lote.estado = 'Cancelado'

        db.session.commit()

        return redirect(

            url_for(
                'cobros_view'
            )

        )

    return render_template(

        'pago/registrar_pago.html',

        venta=venta

    )







def listar_pagos():

    pagos = Pago.query.all()

    return render_template("pago/listar_pagos.html", pagos=pagos)


def editar_pago(id_pago):

    return (
        "No se permite editar pagos. "
        "Si existe un error debe anularse "
        "y registrar un nuevo pago."
    )

def anular_pago(id_pago):

    pago = Pago.query.get_or_404(
        id_pago
    )

    if pago.estado == 'Anulado':

        return redirect(
            url_for(
                'listar_pagos_view'
            )
        )

    venta = Venta.query.get(
        pago.id_venta
    )

    relaciones = PagoCuota.query.filter_by(
        id_pago=id_pago,
        estado='Activo'
    ).all()

    for relacion in relaciones:

        relacion.estado = 'Anulado'

        cuota = Cuota.query.get(
            relacion.id_cuota
        )

        cuota.monto_pagado -= (
            relacion.monto_aplicado
        )
        if cuota.monto_pagado < 0:

            cuota.monto_pagado = 0

        cuota.saldo_cuota += (
            relacion.monto_aplicado
        )
        if cuota.saldo_cuota > cuota.monto:

            cuota.saldo_cuota = cuota.monto

        if cuota.saldo_cuota > 0:

            cuota.estado = 'Pendiente'

        else:

            cuota.estado = 'Pagada'

    pago.estado = 'Anulado'
    
    comprobante = ComprobantePago.query.filter_by(
        id_pago=pago.id_pago
    ).first()

    if comprobante:

        comprobante.estado_validacion = 'Anulado'

    venta.saldo_pendiente += pago.monto

    venta.estado = 'Activo'

    lote = Lote.query.get(
        venta.id_lote
    )

    lote.estado = 'Vendido'

    db.session.commit()

    return redirect(
        url_for(
            'listar_pagos_view'
        )
    )
    
    

