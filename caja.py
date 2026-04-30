from producto import Producto

class Caja:
    def __init__(self):
        self.lista = []
        self.inventario = {}

    def agregar_al_inventario(self, producto):
        self.inventario[producto.codigo] = producto

    def escanear(self, codigo):
        if codigo in self.inventario:
            self.lista.append(self.inventario[codigo])
        else:
            print("producto no existe")

    def subtotal(self):
        total = 0
        for i in self.lista:
            total = total + i.precio
        return total

    def total(self):
        total = 0
        for i in self.lista:
            total = total + i.calcular_precio()
        return total

    def cambio(self, pago):
        total = self.total()
        if pago < total:
            print("no alcanza el dinero")
            return 0
        return pago - total