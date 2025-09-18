class Transaccion:
    def __init__(self, tipo, categoria, monto, descripcion, fecha):
        self.tipo = tipo
        self.categoria = categoria
        self.monto = monto
        self.descripcion = descripcion
        self.fecha = fecha

class Categoria:
    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo