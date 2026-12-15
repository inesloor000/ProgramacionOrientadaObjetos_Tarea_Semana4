# Modelo de un plato de la marisquería
class Producto:
    def __init__(self, nombre, precio, tiempo_preparacion):
        self.nombre = nombre
        self.precio = precio
        self.tiempo_preparacion = tiempo_preparacion  # aqui lo ponemos en minutos 

    # podemos actualizar el precio del plato
    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.precio = nuevo_precio

    def __str__(self):
        return f"Plato: {self.nombre} | Precio: ${self.precio:.2f} | Listo en {self.tiempo_preparacion} min"
