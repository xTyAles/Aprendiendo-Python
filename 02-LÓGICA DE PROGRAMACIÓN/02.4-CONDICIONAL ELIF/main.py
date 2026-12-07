# Sistema de calificaciones

nota = float(input("Ingrese su calificación: "))

if nota < 0 or nota > 20:
    print("Nota invalida.")
elif nota >= 18:
    print("Excelente")
elif nota >= 15:
    print("Muy bueno")
elif nota >= 11:
    print("Aprobado")
else:
    print("Desaprobado")
