from flask import Blueprint, render_template
from database import db

index_bp = Blueprint('index', __name__)

@index_bp.route("/")
def dashboard():
    total_clientes    = db['clientes'].count_documents({})
    total_mascotas    = db['mascotas'].count_documents({})
    total_empleados   = db['empleados'].count_documents({})
    total_inventario  = db['inventario'].count_documents({})
    total_historial   = db['historial'].count_documents({})
    total_facturacion = db['facturacion'].count_documents({})
    
    return render_template('index.html',
        total_clientes=total_clientes,
        total_mascotas=total_mascotas,
        total_empleados=total_empleados,
        total_inventario=total_inventario,
        total_historial=total_historial,
        total_facturacion=total_facturacion
    )