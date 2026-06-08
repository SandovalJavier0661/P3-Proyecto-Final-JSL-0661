from flask import Flask

from routes.index import index_bp
from routes.clientes import clientes_bp
from routes.mascotas import mascotas_bp
from routes.empleados import empleados_bp
from routes.inventario import inventario_bp
from routes.historialclinico import historial_bp
from routes.facturacion import facturacion_bp

app = Flask(__name__)

app.register_blueprint(index_bp)
app.register_blueprint(clientes_bp)
app.register_blueprint(mascotas_bp)
app.register_blueprint(empleados_bp)
app.register_blueprint(inventario_bp)
app.register_blueprint(historial_bp)
app.register_blueprint(facturacion_bp)

if __name__ == '__main__':
    app.run(debug=True, port=5000)