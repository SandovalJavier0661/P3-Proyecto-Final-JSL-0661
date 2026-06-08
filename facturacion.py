from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from bson.objectid import ObjectId

facturacion_bp = Blueprint('facturacion', __name__)
col = db['facturacion']

@facturacion_bp.route("/facturacion")
def formulario_facturacion():
    edit_id = request.args.get('edit_id')
    factura_edit = None
    if edit_id:
        factura_edit = col.find_one({"_id": ObjectId(edit_id)})
    return render_template('facturacionformulario.html', factura_edit=factura_edit)

@facturacion_bp.route("/facturacion/ver")
def ver_tabla():
    lista = list(col.find())
    return render_template('facturacion.html', facturas=lista)

@facturacion_bp.route("/facturacion/guardar", methods=["POST"])
def guardar():
    id_mongo = request.form.get("id_mongo")
    datos = {
        "id_pago": request.form.get("id_pago"),
        "fecha": request.form.get("fecha"),
        "id_dueno": request.form.get("id_dueno"),
        "id_mascota": request.form.get("id_mascota"),
        "servicio": request.form.get("servicio"),
        "metodo": request.form.get("metodo"),
        "monto": request.form.get("monto"),
        "iva": request.form.get("iva"),
        "rfc_cliente": request.form.get("rfc_cliente")
    }
    if id_mongo:
        col.update_one({"_id": ObjectId(id_mongo)}, {"$set": datos})
    else:
        col.insert_one(datos)
    return redirect(url_for('facturacion.ver_tabla'))

@facturacion_bp.route("/facturacion/eliminar/<id>")
def eliminar(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('facturacion.ver_tabla'))