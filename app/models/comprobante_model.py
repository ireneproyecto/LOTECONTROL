from database import db
from datetime import datetime

class ComprobantePago(db.Model):

    __tablename__ = "comprobantes_pago"

    id_comprobante = db.Column(
        db.Integer,
        primary_key=True
    )

    id_pago = db.Column(
        db.Integer,
        db.ForeignKey("pagos.id_pago"),
        nullable=False,
        unique=True
    )

    codigo_comprobante = db.Column(
        db.String(50),
        nullable=False
    )

    fecha_subida = db.Column(
        db.DateTime,
        default=datetime.now
    )

    estado_validacion = db.Column(
        db.String(20),
        default="Pendiente"
    )

    def __repr__(self):

        return (
            f"<Comprobante "
            f"{self.codigo_comprobante}>"
        )



def editar_comprobante(id_comprobante):

    comprobante = ComprobantePago.query.get_or_404(id_comprobante)

    if request.method == "POST":

        comprobante.estado_validacion = request.form["estado_validacion"]

        db.session.commit()

        return redirect(url_for("listar_comprobantes_view"))

    return render_template(
        "comprobante/editar_comprobante.html", comprobante=comprobante
    )