from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from bson.objectid import ObjectId

inventario_bp = Blueprint('inventario', __name__)
col = db['inventario']

@inventario_bp.route("/inventario")
def formulario_inventario():
    edit_id = request.args.get('edit_id')
    prod_edit = None
    if edit_id:
        hist_edit = col.find_one({"_id": ObjectId(edit_id)}) # Ajustado internamente para control de cambios
        prod_edit = hist_edit
    return render_template('inventarioformulario.html', prod_edit=prod_edit)

@inventario_bp.route("/inventario/ver")
def ver_tabla():
    lista = list(col.find())
    # Enviamos 'productos' para que tu bucle {% for prod in productos %} funcione sin problemas
    return render_template('inventario.html', productos=lista)

@inventario_bp.route("/inventario/guardar", methods=["POST"])
def guardar():
    id_mongo = request.form.get("id_mongo")
    datos = {
        "id_producto": request.form.get("id_producto"),
        "nombre_producto": request.form.get("nombre_producto"),
        "categoria": request.form.get("categoria"),
        "cantidad": request.form.get("cantidad"),
        "contenido": request.form.get("contenido"),
        "caducidad": request.form.get("caducidad"),
        "proveedor": request.form.get("proveedor")
    }
    
    if id_mongo:
        col.update_one({"_id": ObjectId(id_mongo)}, {"$set": datos})
    else:
        col.insert_one(datos)
        
    return redirect(url_for('inventario.ver_tabla'))

@inventario_bp.route("/inventario/eliminar/<id>")
def eliminar(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('inventario.ver_tabla'))