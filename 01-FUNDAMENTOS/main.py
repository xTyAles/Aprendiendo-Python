# Tu primera tarea de programación
# Crea un programa que solicite el nombre de un trabajador, su sueldo mensual y la cantidad de meses trabajados. Finalmente, debe mostrar cuánto dinero ha ganado en total.

# Intenta hacerlo sin ayuda. Para resolverlo solamente necesitas lo que acabamos de aprender.

# Mi metodología para enseñarte será:
# - 30 % teoría.
# - 70 % práctica.
# - Dificultad progresiva.
# - Proyectos reales.
# - Evaluaciones al finalizar cada nivel.
# He dividido el curso en niveles porque aprender todo Python de golpe sería poco efectivo. Empezaremos dominando los fundamentos y después avanzaremos hacia proyectos profesionales.

# Cuando termines, puedes enviarme tu código para que lo revise como un profesor, o continuar directamente con la siguiente clase.

nombre = input("Nombre del trabajador: ")
sueldo = float(input("Sueldo mensual: "))
meses_trabajados = int(input("Cantidad de meses trabajados: "))

total = sueldo * meses_trabajados

print(
    f"El trabajador {nombre} con sueldo mensual de {sueldo:.2f}"
    f"ha ganado {total:.2f} por los {meses_trabajados} meses de trabajo."
)
