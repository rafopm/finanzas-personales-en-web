from database import DatabaseManager
from models import Transaccion
from utils import mostrar_menu, mostrar_transacciones, mostrar_resumen_categorias
from datetime import datetime
import os

def main():
    # Asegurar que existe la carpeta data
    os.makedirs('data', exist_ok=True)
    
    # Inicializar base de datos
    db = DatabaseManager()
    
    print("¡Bienvenido a tu Sistema de Finanzas Personales! 💰")
    
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-5): ").strip()
        
        if opcion == "1":
            print("\n➕ AGREGAR TRANSACCIÓN")
            print("-" * 30)
            
            # Validar tipo
            while True:
                tipo = input("Tipo (ingreso/gasto): ").lower().strip()
                if tipo in ['ingreso', 'gasto']:
                    break
                print("❌ Error: debe ser 'ingreso' o 'gasto'")
            
            categoria = input("Categoría (ej: Salario, Comida, Transporte): ").strip()
            
            # Validar monto
            while True:
                try:
                    monto = float(input("Monto: $"))
                    if monto > 0:
                        break
                    print("❌ El monto debe ser mayor a 0")
                except ValueError:
                    print("❌ Ingresa un número válido")
            
            descripcion = input("Descripción (opcional): ").strip()
            
            # Validar fecha
            while True:
                fecha_input = input("Fecha (YYYY-MM-DD) o Enter para hoy: ").strip()
                if not fecha_input:
                    fecha = datetime.now().strftime("%Y-%m-%d")
                    break
                try:
                    datetime.strptime(fecha_input, "%Y-%m-%d")
                    fecha = fecha_input
                    break
                except ValueError:
                    print("❌ Formato de fecha incorrecto. Usa YYYY-MM-DD")
            
            # Crear y guardar transacción
            transaccion = Transaccion(tipo, categoria, monto, descripcion, fecha)
            db.agregar_transaccion(transaccion)
            print("✅ Transacción agregada correctamente!")
        
        elif opcion == "2":
            print("\n📋 TODAS LAS TRANSACCIONES")
            print("-" * 30)
            
            filtrar = input("¿Filtrar por mes y año? (s/n): ").lower().strip()
            
            if filtrar == 's':
                try:
                    mes = int(input("Mes (1-12): "))
                    año = int(input("Año (YYYY): "))
                    transacciones = db.obtener_transacciones(mes, año)
                except ValueError:
                    print("❌ Ingresa números válidos")
                    transacciones = db.obtener_transacciones()
            else:
                transacciones = db.obtener_transacciones()
            
            mostrar_transacciones(transacciones)
        
        elif opcion == "3":
            print("\n💵 BALANCE ACTUAL")
            print("-" * 30)
            
            balance = db.obtener_balance()
            if balance >= 0:
                print(f"✅ Balance positivo: ${balance:.2f}")
            else:
                print(f"⚠️  Balance negativo: ${balance:.2f}")
        
        elif opcion == "4":
            print("\n📊 RESUMEN POR CATEGORÍAS")
            print("-" * 30)
            
            resumen = db.obtener_resumen_categorias()
            mostrar_resumen_categorias(resumen)
        
        elif opcion == "5":
            print("\n👋 ¡Gracias por usar el sistema! Hasta pronto.")
            break
        
        else:
            print("❌ Opción no válida. Por favor elige 1-5.")
        
        input("\nPresiona Enter para continuar...")

if __name__ == "__main__":
    main()