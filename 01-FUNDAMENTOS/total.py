print("=== === === SISTEMA DE COTIZACIONES === === ===")

cliente = input("Nombre del cliente: ")
tour = input("Nombre del tour: ")
personas = int(input("Cantidad de personas en el tour: "))
precio = float(input("Precio por persona: "))

total = personas * precio

print(
    f"=== === === === === === === === ===\nCLiente: {cliente}\nTour: {tour}\nTotal de personas: {personas}\nTotal a pagar: ${total:.2f}"
)
