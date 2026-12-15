# Servicio principal: guarda y gestiona la información
class Restaurante:
    def __init__(self, nombre, direccion):
        self.nombre = nombre
        self.direccion = direccion
        self.lista_productos = [] # lo vamos a llenar con los metodos
        self.lista_clientes = [] # lo vamos a llenar con los metodos

    def añadir_producto(self, producto):
        self.lista_productos.append(producto)

    def añadir_cliente(self, cliente):
        self.lista_clientes.append(cliente)

    # Busca un plato por su nombre
    def buscar_producto(self, nombre):
        for producto in self.lista_productos: # recorremos lista y comparamos
            if producto.nombre == nombre:
                return producto
        return None

    # Muestra todo lo registrado con numeración
    def mostrar_informacion(self):
        print("=" * 50) # para mostrar 50 veces el caracter "="
        print(f"{self.nombre} - {self.direccion}")
        print("=" * 50) # para mostrar 50 veces el caracter "="

        print("\nCarta:")
        numero = 1
        for producto in self.lista_productos:
            print(f"{numero}. {producto}")
            numero += 1

        print("\nMesas ocupadas:")
        for cliente in self.lista_clientes:
            print(f"* {cliente}")
