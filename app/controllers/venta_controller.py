from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask_login import current_user
from datetime import date
from datetime import timedelta
from flask import flash, get_flashed_messages

from database import db

from app.models.venta_model import Venta
from app.models.cliente_model import Cliente
from app.models.lote_model import Lote
from app.models.cuota_model import Cuota
from app.models.pago_model import Pago
from app.models.comprobante_model import ComprobantePago
from datetime import datetime
from datetime import datetime
from dateutil.relativedelta import relativedelta

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO
from flask import Response






def registrar_venta():
    if request.method == 'POST':

        id_cliente = request.form['id_cliente']

        id_lote = request.form['id_lote']

        precio_acordado = float(
            request.form['precio_acordado']
        )

        cuota_inicial = float(
            request.form['cuota_inicial']
        )

        cantidad_cuotas = int(
            request.form['cantidad_cuotas']
        )

        saldo_pendiente = round(
            precio_acordado -
            cuota_inicial,
            2
        )

        monto_cuota = round(
            saldo_pendiente /
            cantidad_cuotas,
            2
        )

        venta = Venta(
            id_cliente=id_cliente,
            id_lote=id_lote,
            id_usuario_registro=current_user.id_usuario,
            precio_acordado=precio_acordado,
            cuota_inicial=cuota_inicial,
            saldo_pendiente=saldo_pendiente,
            cantidad_cuotas=cantidad_cuotas,
            monto_cuota=monto_cuota,
            estado='Activo'
        )

        db.session.add(venta)
        db.session.flush()
        
        if cuota_inicial > 0:

            pago_inicial = Pago(

                id_venta=venta.id_venta,

                monto=cuota_inicial,

                metodo_pago='Cuota Inicial',


                observacion='Pago inicial registrado automáticamente',

                registrado_por=current_user.id_usuario,

                estado='Activo'
            )

            db.session.add(
                pago_inicial
            )

            db.session.flush()
            
            pago_inicial.numero_transaccion = (
                f"PG-{pago_inicial.id_pago:06d}"
            )
        
            comprobante = ComprobantePago(

                id_pago=pago_inicial.id_pago,

                    codigo_comprobante=(
                        f"COMP-{datetime.now().strftime('%Y%m%d')}-{pago_inicial.id_pago}"
                    ),

                    estado_validacion='Validado'
            )

            db.session.add(
                comprobante
            )

        lote = Lote.query.get(id_lote)
        lote.estado = 'Vendido'


        for numero in range(1, cantidad_cuotas + 1):

            cuota = Cuota(
                id_venta=venta.id_venta,
                numero_cuota=numero,
                fecha_vencimiento=date.today() + relativedelta(months=numero),
                monto=monto_cuota,
                monto_pagado=0,
                saldo_cuota=monto_cuota,
                estado='Pendiente'
            )

            db.session.add(cuota)

        db.session.commit()

        return redirect(
            url_for('listar_ventas_view')
        )

    clientes = Cliente.query.filter_by(
        estado='Activo'
    ).all()

    lotes = Lote.query.filter_by(
        estado='Disponible'
    ).all()

    return render_template(
        'venta/registrar_venta.html',
        clientes=clientes,
        lotes=lotes
    )





def listar_ventas():
    get_flashed_messages()
    ventas = Venta.query.all()
    
    # 👇 Crear lista de IDs de ventas con pagos
    ventas_con_pagos = []
    for venta in ventas:
        pagos_count = Pago.query.filter_by(
            id_venta=venta.id_venta,
            estado='Activo'
        ).count()
        if pagos_count > 0:
            ventas_con_pagos.append(venta.id_venta)
    
    return render_template(
        'venta/listar_ventas.html',
        ventas=ventas,
        ventas_con_pagos=ventas_con_pagos  # ← Pasar esta variable
    )



def editar_venta(id_venta):

    venta = Venta.query.get_or_404(
        id_venta
    )

    pagos = Pago.query.filter_by(
        id_venta=venta.id_venta,
        estado='Activo'
    ).count()

    if pagos > 0:
        flash('⚠️ No se puede editar esta venta porque ya tiene pagos registrados.', 'error')
        return redirect(url_for('listar_ventas_view'))

    if request.method == 'POST':

        venta.precio_acordado = float(
            request.form['precio_acordado']
        )

        venta.cuota_inicial = float(
            request.form['cuota_inicial']
        )

        venta.cantidad_cuotas = int(
            request.form['cantidad_cuotas']
        )

        venta.saldo_pendiente = round(
            venta.precio_acordado -
            venta.cuota_inicial,
            2
        )

        venta.monto_cuota = round(
            venta.saldo_pendiente /
            venta.cantidad_cuotas,
            2
        )

        db.session.commit()

        return redirect(
            url_for(
                'listar_ventas_view'
            )
        )

    return render_template(
        'venta/editar_venta.html',
        venta=venta
    )


def estado_cuenta(id_venta):

    venta = Venta.query.get_or_404(
        id_venta
    )

    cliente = Cliente.query.get(
        venta.id_cliente
    )

    lote = Lote.query.get(
        venta.id_lote
    )

    cuotas = Cuota.query.filter_by(
        id_venta=venta.id_venta
    ).order_by(
        Cuota.numero_cuota
    ).all()

    pagos = Pago.query.filter_by(
        id_venta=venta.id_venta
    ).order_by(
        Pago.id_pago
    ).all()

    return render_template(
        'venta/estado_cuenta.html',
        venta=venta,
        cliente=cliente,
        lote=lote,
        cuotas=cuotas,
        pagos=pagos,
        tipo_cambio = 6.,
        fecha_actual=datetime.now()
    )
    

def estado_cuenta_pdf(id_venta):

    venta = Venta.query.get_or_404(
        id_venta
    )

    cliente = Cliente.query.get(
        venta.id_cliente
    )

    lote = Lote.query.get(
        venta.id_lote
    )

    cuotas = Cuota.query.filter_by(
        id_venta=venta.id_venta
    ).order_by(
        Cuota.numero_cuota
    ).all()

    pagos = Pago.query.filter_by(
        id_venta=venta.id_venta
    ).order_by(
        Pago.id_pago
    ).all()


    from io import BytesIO
    from flask import Response
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.lib.pagesizes import letter


    buffer = BytesIO()


    pdf = Canvas(
        buffer,
        pagesize=letter
    )


    y = 750


    pdf.setFont(
        "Helvetica-Bold",
        16
    )

    pdf.drawString(
        180,
        y,
        "ESTADO DE CUENTA"
    )


    y -= 40


    pdf.setFont(
        "Helvetica",
        11
    )


    pdf.drawString(
        50,
        y,
        f"Cliente: {cliente.nombre} {cliente.apellido_paterno} {cliente.apellido_materno}"
    )


    y -= 20


    pdf.drawString(
        50,
        y,
        f"CI: {cliente.ci}"
    )


    y -= 20


    pdf.drawString(
        50,
        y,
        f"Venta: V-{venta.id_venta:05d}"
    )


    y -= 20


    pdf.drawString(
        50,
        y,
        f"Saldo pendiente: Bs. {venta.saldo_pendiente}"
    )


    y -= 40


    pdf.setFont(
        "Helvetica-Bold",
        12
    )

    pdf.drawString(
        50,
        y,
        "CUOTAS"
    )


    y -= 25


    pdf.setFont(
        "Helvetica",
        10
    )


    for cuota in cuotas:


        pdf.drawString(
            50,
            y,
            f"{cuota.numero_cuota} - {cuota.estado} - Bs. {cuota.monto}"
        )


        y -= 18



    y -= 20


    pdf.setFont(
        "Helvetica-Bold",
        12
    )


    pdf.drawString(
        50,
        y,
        "PAGOS REALIZADOS"
    )


    y -= 25


    pdf.setFont(
        "Helvetica",
        10
    )


    for pago in pagos:

        pdf.drawString(
            50,
            y,
            f"Pago: Bs. {pago.monto} - {pago.metodo_pago}"
        )

        y -= 18



    pdf.save()


    buffer.seek(0)


    return Response(
        buffer,
        mimetype="application/pdf",
        headers={
            "Content-Disposition":
            f"attachment; filename=Estado_Cuenta_V-{venta.id_venta}.pdf"
        }
    )




