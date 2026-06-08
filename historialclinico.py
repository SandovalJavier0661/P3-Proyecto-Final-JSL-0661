from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from bson.objectid import ObjectId

historial_bp = Blueprint('historial', __name__)
col = db['historialclinico']

@historial_bp.route("/historialclinico")
def formulario_historial():
    edit_id = request.args.get('edit_id')
    hist_edit = None
    if edit_id:
        hist_edit = col.find_one({"_id": ObjectId(edit_id)})
    return render_template('historialclinicoformulario.html', hist_edit=hist_edit)

@historial_bp.route("/historialclinico/ver")
def ver_tabla():
    lista = list(col.find())
    return render_template('historialclinico.html', historiales=lista)

@historial_bp.route("/historialclinico/guardar", methods=["POST"])
def guardar():
    id_mongo = request.form.get("id_mongo")
    datos = {
        "id_historial": request.form.get("id_historial"),
        "fecha": request.form.get("fecha"),
        "id_mascota": request.form.get("id_mascota"),
        "diagnostico": request.form.get("diagnostico"),
        "tratamiento": request.form.get("tratamiento"),
        "vacunas": request.form.get("vacunas"),
        "notes": request.form.get("notes")
    }
    
    if id_mongo:
        col.update_one({"_id": ObjectId(id_mongo)}, {"$set": datos})
    else:
        col.insert_one(datos)
        
    return redirect(url_for('historial.ver_tabla'))

@historial_bp.route("/historialclinico/eliminar/<id>")
def eliminar(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('historial.ver_tabla'))