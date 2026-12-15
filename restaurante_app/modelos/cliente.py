# Modelo de un cliente que ocupa una mesa
class Cliente:
    def __init__(self, nombre, mesa, personas):
        self.nombre = nombre
        self.mesa = mesa
        self.personas = personas  # cuantas personas hay en la mesa

    # permite mover al cliente a otra mesa
    def cambiar_mesa(self, nueva_mesa):
        self.mesa = nueva_mesa

    def __str__(self):
        return f"Mesa {self.mesa}: {self.nombre} ({self.personas} personas)"
