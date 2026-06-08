from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from bson.objectid import ObjectId

mascotas_bp = Blueprint('mascotas', __name__)
col = db['mascotas']

@mascotas_bp.route("/mascotas")
def formulario_mascota():
    edit_id = request.args.get('edit_id')
    masc_edit = None
    if edit_id:
        masc_edit = col.find_one({"_id": ObjectId(edit_id)})
    return render_template('mascotasformulario.html', masc_edit=masc_edit)

@mascotas_bp.route("/mascotas/ver")
def ver_tabla():
    lista = list(col.find())
    return render_template('mascotas.html', mascotas=lista)

@mascotas_bp.route("/mascotas/guardar", methods=["POST"])
def guardar():
    id_mongo = request.form.get("id_mongo")
    datos = {
        "id_mascota": request.form.get("id_mascota"),
        "nombre_mascota": request.form.get("nombre_mascota"),
        "especie": request.form.get("especie"),
        "raza": request.form.get("raza"),
        "edad_mascota": request.form.get("edad_mascota"),
        "peso": request.form.get("peso"),
        "microchip": request.form.get("microchip"),
        "vacunas": request.form.get("vacunas"),
        "id_dueno": request.form.get("id_dueno")
    }
    
    if id_mongo:
        col.update_one({"_id": ObjectId(id_mongo)}, {"$set": datos})
    else:
        col.insert_one(datos)
        
    return redirect(url_for('mascotas.ver_tabla'))

@mascotas_bp.route("/mascotas/eliminar/<id>")
def eliminar(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('mascotas.ver_tabla'))