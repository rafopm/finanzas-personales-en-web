import sqlite3
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path='data/finanzas.db'):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.crear_tablas()
    
    def crear_tablas(self):
        cursor = self.conn.cursor()
        
        # Tabla de transacciones
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transacciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tipo TEXT NOT NULL,
                categoria TEXT NOT NULL,
                monto REAL NOT NULL,
                descripcion TEXT,
                fecha DATE NOT NULL
            )
        ''')
        
        self.conn.commit()
    
    def agregar_transaccion(self, transaccion):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO transacciones (tipo, categoria, monto, descripcion, fecha)
            VALUES (?, ?, ?, ?, ?)
        ''', (transaccion.tipo, transaccion.categoria, transaccion.monto, 
              transaccion.descripcion, transaccion.fecha))
        self.conn.commit()
    
    def obtener_transacciones(self, mes=None, año=None):
        cursor = self.conn.cursor()
        
        if mes and año:
            cursor.execute('''
                SELECT * FROM transacciones 
                WHERE strftime('%m', fecha) = ? AND strftime('%Y', fecha) = ?
                ORDER BY fecha DESC
            ''', (str(mes).zfill(2), str(año)))
        else:
            cursor.execute('SELECT * FROM transacciones ORDER BY fecha DESC')
        
        return cursor.fetchall()
    
    def obtener_balance(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT SUM(monto) FROM transacciones WHERE tipo = "ingreso"')
        ingresos = cursor.fetchone()[0] or 0
        
        cursor.execute('SELECT SUM(monto) FROM transacciones WHERE tipo = "gasto"')
        gastos = cursor.fetchone()[0] or 0
        
        return ingresos - gastos
    
    def obtener_resumen_categorias(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT categoria, tipo, SUM(monto) 
            FROM transacciones 
            GROUP BY categoria, tipo
            ORDER BY tipo, SUM(monto) DESC
        ''')
        return cursor.fetchall()