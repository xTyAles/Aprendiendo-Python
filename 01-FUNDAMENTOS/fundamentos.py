# 1. Primer código en Python "print()"

print("Hola  mundo")
print("Estoy aprendiendo Python")
print(10 + 5)


# 2. Variables: Son como cajas que puedes guardar información dentro y usarlas después.

nombre = "Alex"
edad = 17
precio = 67.67

print(nombre)
print(edad)
print(precio)

# 2.1. Se puede cambiar el contenido de la variable.

dinero = 6060
dinero = dinero + 707

print(dinero)


# 3. Tipos de datos: str (texto), int (numero entero), float (numero decimal), bool (verdadero o falso)

nombre = "Ales"  # str
edad = 19  # int
precio = 67.67  # float
estudiante = True  # bool

# 3.1. Se utiliza type() para conocer el tipo de dato de una variable

print(type(estudiante))


# 4. Operadores matemáticos (+, -, *, /, //, %, **)

# // (division entera)
a = 10
b = 3

resultado = a // b

print(resultado)

# % (residuo)
a = 10
b = 3

resultado = a % b

print(resultado)

# ** (potencia)
a = 10
b = 3

resultado = a**b

print(resultado)


# 5. Solicitar información con input()

nombre = input("¿Cómo te llamas?: ")
print("Hola", nombre)

# 5.1. Convertir input() de texto a número

edad = int(input("Ingresa tu edad: "))
print("El próximo año tendrás:", edad + 1)


# 6. F-strings, permiten combinar textos y variables

nombre = "Alex"
edad = 19
precio = 100

print(
    f"Hola {nombre} para el próximo año tendrás {edad + 1}, y el precio de eso es de S/{precio}"
)
