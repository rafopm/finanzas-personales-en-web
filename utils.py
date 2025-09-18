from tabulate import tabulate

def mostrar_menu():
    print("\n" + "="*50)
    print("💰 SISTEMA DE FINANZAS PERSONALES")
    print("="*50)
    print("1. Agregar transacción")
    print("2. Ver todas las transacciones")
    print("3. Ver balance actual")
    print("4. Resumen por categorías")
    print("5. Salir")
    print("="*50)

def mostrar_transacciones(transacciones):
    if not transacciones:
        print("No hay transacciones registradas")
        return
    
    headers = ["ID", "Tipo", "Categoría", "Monto", "Descripción", "Fecha"]
    table = []
    
    for trans in transacciones:
        # Color según el tipo
        tipo = "🟢 INGRESO" if trans[1] == "ingreso" else "🔴 GASTO"
        
        table.append([
            trans[0],
            tipo,
            trans[2],
            f"${trans[3]:.2f}",
            trans[4] or "Sin descripción",
            trans[5]
        ])
    
    print(tabulate(table, headers=headers, tablefmt="grid"))

def mostrar_resumen_categorias(resumen):
    if not resumen:
        print("No hay datos para mostrar")
        return
    
    headers = ["Categoría", "Tipo", "Total"]
    table = []
    
    for item in resumen:
        tipo = "🟢 INGRESO" if item[1] == "ingreso" else "🔴 GASTO"
        table.append([item[0], tipo, f"${item[2]:.2f}"])
    
    print(tabulate(table, headers=headers, tablefmt="grid"))