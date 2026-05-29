class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Factura:
    def __init__(self):
        self.items = []

    def añadir(self, producto):
        self.items.append(producto)

    def totalConIva(self):
        return sum(p.precio for p in self.items) * 1.19
    
factura = Factura()
factura.añadir(Producto("Teclado", 110990))
factura.añadir(Producto("Mouse", 59990))

for item in factura.items:
    print(f"{item.nombre}: ${item.precio}")

print(f"Total con IVA: ${factura.totalConIva():.0f}")
