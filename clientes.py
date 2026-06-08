from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from bson.objectid import ObjectId

clientes_bp = Blueprint('clientes', __name__)
col = db['clientes']

@clientes_bp.route("/clientes")
def formulario_cliente():
    edit_id = request.args.get('edit_id')
    cliente_edit = None
    if edit_id:
        cliente_edit = col.find_one({"_id": ObjectId(edit_id)})
    return render_template('clientesformulario.html', cliente_edit=cliente_edit)

@clientes_bp.route("/clientes/ver")
def ver_tabla():
    lista = list(col.find())
    return render_template('clientes.html', clientes=lista)

@clientes_bp.route("/clientes/guardar", methods=["POST"])
def guardar():
    id_mongo = request.form.get("id_mongo")
    datos = {
        "id_dueno": request.form.get("id_dueno"),
        "nombre_dueno": request.form.get("nombre_dueno"),
        "id_mascota": request.form.get("id_mascota"),
        "nombre_mascota": request.form.get("nombre_mascota"),
        "direccion": request.form.get("direccion"),
        "telefono": request.form.get("telefono"),
        "telefono_emergencia": request.form.get("telefono_emergencia")
    }
    if id_mongo:
        col.update_one({"_id": ObjectId(id_mongo)}, {"$set": datos})
    else:
        col.insert_one(datos)
    return redirect(url_for('clientes.ver_tabla'))

@clientes_bp.route("/clientes/eliminar/<id>")
def eliminar(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('clientes.ver_tabla'))