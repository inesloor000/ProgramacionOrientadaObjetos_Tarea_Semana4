# Estudiante: Inés María Loor Párraga
from servicios.restaurante import Restaurante #importamos
from modelos.producto import Producto #importamos
from modelos.cliente import Cliente #importamos

# Crear el objeto principal del restaurante
marisqueria = Restaurante("La Perla del Mar", "Av. del Malecón")

# Crear y añadir los platos gracias al servicio
marisqueria.añadir_producto(Producto("Ceviche de camarón", 6.00, 15))
marisqueria.añadir_producto(Producto("Arroz marinero", 7.50, 25))
marisqueria.añadir_producto(Producto("Encebollado", 3.00, 10))

# crear y añadir los clientes
cliente_uno = Cliente("Pedro Alcívar", 2, 4)
cliente_dos = Cliente("Rosa Delgado", 5, 2)
marisqueria.añadir_cliente(cliente_uno)
marisqueria.añadir_cliente(cliente_dos)

# Mostrar la información registrada
marisqueria.mostrar_informacion()

# Hacer algunos cambios
print("\n>>> Actualizando datos...")
cliente_uno.cambiar_mesa(8)
print(cliente_uno)

plato = marisqueria.buscar_producto("Encebollado")
if plato is not None: # en el caso que no se encuentre el plato
    plato.cambiar_precio(3.50)
    print(plato)
