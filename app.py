from flask import Flask, render_template, request, redirect, url_for, flash
from database import DatabaseManager
from models import Transaccion
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'  # Para mensajes flash

# Inicializar base de datos
def get_db():
    os.makedirs('data', exist_ok=True)
    return DatabaseManager()

@app.route('/')
def index():
    db = get_db()
    balance = db.obtener_balance()
    
    # Últimas 5 transacciones
    transacciones = db.obtener_transacciones()[:5]
    
    return render_template('index.html', 
                         balance=balance, 
                         transacciones=transacciones)

@app.route('/transacciones')
def ver_transacciones():
    db = get_db()
    
    # Filtrar por mes/año si se especifica
    mes = request.args.get('mes')
    año = request.args.get('año')
    
    if mes and año:
        transacciones = db.obtener_transacciones(int(mes), int(año))
    else:
        transacciones = db.obtener_transacciones()
    
    return render_template('transacciones.html', transacciones=transacciones)

@app.route('/agregar', methods=['GET', 'POST'])
def agregar_transaccion():
    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            tipo = request.form['tipo']
            categoria = request.form['categoria']
            monto = float(request.form['monto'])
            descripcion = request.form['descripcion']
            fecha = request.form['fecha'] or datetime.now().strftime("%Y-%m-%d")
            
            # Validaciones básicas
            if tipo not in ['ingreso', 'gasto']:
                flash('Tipo debe ser ingreso o gasto', 'error')
                return redirect(url_for('agregar_transaccion'))
            
            if monto <= 0:
                flash('El monto debe ser mayor a 0', 'error')
                return redirect(url_for('agregar_transaccion'))
            
            # Crear y guardar transacción
            transaccion = Transaccion(tipo, categoria, monto, descripcion, fecha)
            db = get_db()
            db.agregar_transaccion(transaccion)
            
            flash('Transacción agregada correctamente!', 'success')
            return redirect(url_for('index'))
            
        except ValueError:
            flash('Error en los datos ingresados', 'error')
            return redirect(url_for('agregar_transaccion'))
    
    return render_template('agregar.html')

@app.route('/resumen')
def resumen():
    db = get_db()
    resumen_categorias = db.obtener_resumen_categorias()
    
    # Separar ingresos y gastos
    ingresos = [item for item in resumen_categorias if item[1] == 'ingreso']
    gastos = [item for item in resumen_categorias if item[1] == 'gasto']
    
    return render_template('resumen.html', 
                         ingresos=ingresos, 
                         gastos=gastos)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)