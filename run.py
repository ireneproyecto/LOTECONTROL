from flask import Flask

from config.config import Config
from database import db
from app.models.usuario_model import Usuario
from flask_migrate import Migrate
from app.utils.security import bcrypt
from app.utils.login_manager import login_manager
from app.controllers.auth_controller import login
from flask_login import login_required
from flask import render_template
from flask import redirect, url_for
from flask_login import current_user


from app.models.cliente_model import Cliente
from app.controllers.cliente_controller import (
    registrar_cliente,
    listar_clientes,
    editar_cliente,
    desactivar_cliente,
)
from app.models.urbanizacion_model import Urbanizacion
from app.controllers.urbanizacion_controller import (
    registrar_urbanizacion,
    listar_urbanizaciones,
    editar_urbanizacion,
    desactivar_urbanizacion,
)

from app.models.lote_model import Lote
from app.controllers.lote_controller import (
    registrar_lote,
    listar_lotes,
    editar_lote,
    desactivar_lote,
)

from app.models.venta_model import Venta
from app.controllers.venta_controller import (
    registrar_venta,
    listar_ventas,
    editar_venta,
)

from app.models.pago_model import Pago
from app.controllers.pago_controller import (
    registrar_pago,
    listar_pagos,
    editar_pago,
    anular_pago
)


from app.models.comprobante_model import ComprobantePago
from app.controllers.comprobante_controller import (
    registrar_comprobante,
    listar_comprobantes,
    editar_comprobante,
)

from app.models.contrato_model import Contrato
from app.controllers.contrato_controller import (
    registrar_contrato,
    listar_contratos,
    editar_contrato,
)


from app.models.cuota_model import Cuota
from app.controllers.cuota_controller import listar_cuotas, editar_cuota

from app.models.pago_cuota_model import PagoCuota
from app.controllers.venta_controller import *
from app.controllers.cobro_controller import cobros
from app.controllers.pago_controller import registrar_pago
from app.controllers.documento_controller import documento, buscar_estado_cuenta
from app.controllers.documento_controller import documento, historial_urbanizaciones
from app.controllers.venta_controller import estado_cuenta, estado_cuenta_pdf
from app.controllers.documento_controller import historial_lotes
from app.controllers.documento_controller import historial_clientes
from app.controllers.documento_controller import historial_ventas
from app.controllers.documento_controller import historial_pagos


app = Flask(__name__, template_folder="app/templates", static_folder="app/static")
app.config.from_object(Config)

db.init_app(app)
migrate = Migrate(app, db)
bcrypt.init_app(app)
login_manager.init_app(app)


@app.route("/")
def inicio():
    # Si el usuario ya está logueado, va al dashboard
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    # Si no, va al login
    return redirect(url_for('login_view'))

@app.route("/login", methods=["GET", "POST"])
def login_view():
    return login()



@app.route("/clientes/registrar", methods=["GET", "POST"])
@login_required
def registrar_cliente_view():
    return registrar_cliente()


@app.route("/clientes")
@login_required
def listar_clientes_view():
    return listar_clientes()


@app.route("/clientes/editar/<int:id_cliente>", methods=["GET", "POST"])
@login_required
def editar_cliente_view(id_cliente):

    return editar_cliente(id_cliente)


@app.route("/clientes/desactivar/<int:id_cliente>")
@login_required
def desactivar_cliente_view(id_cliente):

    return desactivar_cliente(id_cliente)


@app.route("/urbanizaciones/registrar", methods=["GET", "POST"])
@login_required
def registrar_urbanizacion_view():

    return registrar_urbanizacion()


@app.route("/urbanizaciones")
@login_required
def listar_urbanizaciones_view():

    return listar_urbanizaciones()


@app.route("/urbanizaciones/editar/<int:id_urbanizacion>", methods=["GET", "POST"])
@login_required
def editar_urbanizacion_view(id_urbanizacion):

    return editar_urbanizacion(id_urbanizacion)


@app.route("/urbanizaciones/desactivar/<int:id_urbanizacion>")
@login_required
def desactivar_urbanizacion_view(id_urbanizacion):

    return desactivar_urbanizacion(id_urbanizacion)


@app.route("/lotes/registrar", methods=["GET", "POST"])
@login_required
def registrar_lote_view():

    return registrar_lote()


@app.route("/lotes")
@login_required
def listar_lotes_view():

    return listar_lotes()


@app.route("/lotes/editar/<int:id_lote>", methods=["GET", "POST"])
@login_required
def editar_lote_view(id_lote):

    return editar_lote(id_lote)


@app.route("/lotes/desactivar/<int:id_lote>")
@login_required
def desactivar_lote_view(id_lote):

    return desactivar_lote(id_lote)


@app.route("/ventas/registrar", methods=["GET", "POST"])
@login_required
def registrar_venta_view():

    return registrar_venta()


@app.route("/ventas")
@login_required
def listar_ventas_view():

    return listar_ventas()


@app.route("/ventas/editar/<int:id_venta>", methods=["GET", "POST"])
@login_required
def editar_venta_view(id_venta):

    return editar_venta(id_venta)




@app.route("/pagos")
@login_required
def listar_pagos_view():

    return listar_pagos()


@app.route("/pagos/editar/<int:id_pago>", methods=["GET", "POST"])
@login_required
def editar_pago_view(id_pago):

    return editar_pago(id_pago)


@app.route("/pagos/anular/<int:id_pago>")
@login_required
def anular_pago_view(id_pago):

    return anular_pago(id_pago)


@app.route("/comprobantes/registrar", methods=["GET", "POST"])
@login_required
def registrar_comprobante_view():

    return registrar_comprobante()


@app.route("/comprobantes")
@login_required
def listar_comprobantes_view():

    return listar_comprobantes()


@app.route("/comprobantes/editar/<int:id_comprobante>", methods=["GET", "POST"])
@login_required
def editar_comprobante_view(id_comprobante):

    return editar_comprobante(id_comprobante)


@app.route("/contratos/registrar", methods=["GET", "POST"])
@login_required
def registrar_contrato_view():

    return registrar_contrato()


@app.route("/contratos")
@login_required
def listar_contratos_view():

    return listar_contratos()


@app.route("/contratos/editar/<int:id_contrato>", methods=["GET", "POST"])
@login_required
def editar_contrato_view(id_contrato):

    return editar_contrato(id_contrato)


@app.route("/cuotas")
@login_required
def listar_cuotas_view():

    return listar_cuotas()


@app.route("/cuotas/editar/<int:id_cuota>", methods=["GET", "POST"])
@login_required
def editar_cuota_view(id_cuota):

    return editar_cuota(id_cuota)


@app.route(
    '/ventas/estado-cuenta/<int:id_venta>'
)
@login_required
def estado_cuenta_view(id_venta):

    return estado_cuenta(
        id_venta
    )

@app.route('/ventas/estado-cuenta/pdf/<int:id_venta>')
@login_required
def estado_cuenta_pdf_view(id_venta):

    return estado_cuenta_pdf(id_venta)




@app.route('/cobros', methods=['GET','POST'])
@login_required
def cobros_view():

    return cobros()

@app.route('/pagos/registrar/<int:id_venta>', methods=['GET','POST'])
@login_required
def registrar_pago_view(id_venta):

    return registrar_pago(id_venta)


@app.route('/dashboard')
@login_required
def dashboard():

    from app.models.lote_model import Lote
    from app.models.cliente_model import Cliente


    lotes_disponibles = Lote.query.filter_by(
        estado="Disponible"
    ).count()


    total_clientes = Cliente.query.count()



    return render_template(
        "dashboard.html",

        lotes_disponibles=lotes_disponibles,

        total_clientes=total_clientes
    )


@app.route("/documento")
@login_required
def documento_view():

    return documento()



@app.route("/documentos/estado-cuenta", methods=["GET","POST"])
@login_required
def buscar_estado_cuenta_view():

    return buscar_estado_cuenta()   



@app.route("/documentos/historial-urbanizaciones")
@login_required
def historial_urbanizaciones_view():

    return historial_urbanizaciones()


@app.route("/documentos/historial-lotes")
@login_required
def historial_lotes_view():

    return historial_lotes()


@app.route("/documentos/historial-clientes")
@login_required
def historial_clientes_view():

    return historial_clientes()



@app.route("/documentos/historial-ventas")
@login_required
def historial_ventas_view():

    return historial_ventas()

@app.route("/documentos/historial-pagos")
@login_required
def historial_pagos_view():

    return historial_pagos()




@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))


if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=False, port=5000)
    
    
