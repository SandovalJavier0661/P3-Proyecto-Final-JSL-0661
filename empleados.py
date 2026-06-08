from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from bson.objectid import ObjectId

empleados_bp = Blueprint('empleados', __name__)
col = db['empleados']

@empleados_bp.route("/empleados")
def formulario_empleado():
    edit_id = request.args.get('edit_id')
    empleado_edit = None
    if edit_id:
        empleado_edit = col.find_one({"_id": ObjectId(edit_id)})
    return render_template('empleadosformulario.html', empleado_edit=empleado_edit)

@empleados_bp.route("/empleados/ver")
def ver_tabla():
    lista = list(col.find())
    return render_template('empleados.html', empleados=lista)

@empleados_bp.route("/empleados/guardar", methods=["POST"])
def guardar():
    id_mongo = request.form.get("id_mongo")
    datos = {
        "id_empleado": request.form.get("id_empleado"),
        "nombre": request.form.get("nombre"),
        "cargo": request.form.get("cargo"),
        "direccion": request.form.get("direccion"),
        "telefono": request.form.get("telefono"),
        "sueldo": request.form.get("sueldo"),
        "cedula": request.form.get("cedula"),
        "rfc": request.form.get("rfc"),
        "especialidad": request.form.get("especialidad"),
        "horario": request.form.get("horario"),
        "disponibilidad": request.form.get("disponibilidad")
    }
    if id_mongo:
        col.update_one({"_id": ObjectId(id_mongo)}, {"$set": datos})
    else:
        col.insert_one(datos)
    return redirect(url_for('empleados.ver_tabla'))

@empleados_bp.route("/empleados/eliminar/<id>")
def eliminar(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('empleados.ver_tabla'))