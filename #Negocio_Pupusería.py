total = 0

print("========== MENÚ ==========")
print("1. Pupusas             - $0.35")
print("2. Especialidades      - $0.75")
print("3. Soda normal         - $0.75")
print("4. Soda de lata        - $1.00")
print("5. Botella de agua     - $0.65")
print("6. Café normal         - $0.35")
print("7. Café con cremora    - $0.45")
print("8. Chocolate           - $50.00")
print("9. Jugo                - $0.75")
print("10. Jugo de lata       - $0.75")
print("11. Bolsa de agua      - $0.20")
print("12. Fresco             - $0.35")
print("13. Pan dulce          - $0.35")
print("0. TERMINAR COMPRA")
print("==========================")

while True:
    opcion = int(input("Seleccione un producto: "))

    if opcion == 0:
        print("\nCompra terminada.")
        break

    if opcion == 1:
        producto = "Pupusas"
        precio = 0.35
    elif opcion == 2:
        producto = "Especialidades"
        precio = 0.75
    elif opcion == 3:
        producto = "Soda normal"
        precio = 0.75
    elif opcion == 4:
        producto = "Soda de lata"
        precio = 1.00
    elif opcion == 5:
        producto = "Botella de agua"
        precio = 0.65
    elif opcion == 6:
        producto = "Café normal"
        precio = 0.35
    elif opcion == 7:
        producto = "Café con cremora"
        precio = 0.45
    elif opcion == 8:
        producto = "Chocolate"
        precio = 50.00
    elif opcion == 9:
        producto = "Jugo"
        precio = 0.75
    elif opcion == 10:
        producto = "Jugo de lata"
        precio = 0.75
    elif opcion == 11:
        producto = "Bolsa de agua"
        precio = 0.20
    elif opcion == 12:
        producto = "Fresco"
        precio = 0.35
    elif opcion == 13:
        producto = "Pan dulce"
        precio = 0.35
    else:
        print("Opción no válida.")
        continue

    cantidad = int(input("¿Cuántas unidades desea?: "))

    subtotal = precio * cantidad
    total = total + subtotal

    print(f"{cantidad} x {producto} = ${subtotal:.2f}")

print("\n========== CUENTA ==========")
print(f"Total a pagar: ${total:.2f}")

dinero = float(input("Ingrese el dinero entregado: $"))

if dinero >= total:
    cambio = dinero - total
    print(f"Cambio: ${cambio:.2f}")
else:
    falta = total - dinero
    print(f"Dinero insuficiente. Le faltan: ${falta:.2f}")