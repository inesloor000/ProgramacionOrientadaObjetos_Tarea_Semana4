# Marisquería La Perla del Mar

**Estudiante:** Inés María Loor Párraga

## Objetivo
Practicar la organización de un proyecto en módulos usando Programación Orientada a Objetos en Python.

## Para ejecutarlo
```
cd restaurante_app
python main.py
```

## Estructura del proyecto
```
restaurante_app/
├── modelos/
│   ├── cliente.py       # Cliente: datos de la mesa y cambio de mesa
│   └── producto.py      # Producto: datos del plato, precio y tiempo de preparación
├── servicios/
│   └── restaurante.py   # Restaurante: registra, busca y muestra productos y clientes
└── main.py              # Punto de entrada: crea la marisquería y prueba los cambios
```

## Reflexión al concluir la tarea
Separar los modelos, el servicio y el main hace que cada archivo tenga una sola responsabilidad: cliente.py y producto.py describen los datos, restaurante.py se encarga de administrarlos y main.py solo los utiliza. Así es más fácil encontrar errores, cambiar una parte sin afectar las demás y reutilizar las clases en otros programas.
