import unittest
from caja import Caja
from producto import Producto

class TestCaja(unittest.TestCase):

    def test_caja(self):
        caja = Caja()

        p1 = Producto("2", "leche", 80, 10)
        p2 = Producto("10", "galleta", 25)
        p3 = Producto("20", "refresco", 100, 5)

        caja.agregar_al_inventario(p1)
        caja.agregar_al_inventario(p2)
        caja.agregar_al_inventario(p3)

        caja.escanear("2")
        caja.escanear("10")
        caja.escanear("20")

        self.assertEqual(caja.subtotal(), 205)
        self.assertEqual(caja.total(), 192)
        self.assertEqual(caja.cambio(200), 8)


if __name__ == "__main__":
    unittest.main()