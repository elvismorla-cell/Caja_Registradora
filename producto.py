class Producto:
    def __init__(self, codigo, nombre, precio, descuento=0):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.descuento = descuento

    def calcular_precio(self):
        # aplica descuento si tiene
        if self.descuento > 0:
            return self.precio - (self.precio * self.descuento / 100)
        return self.precio