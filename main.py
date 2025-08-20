# CONVERSOR DE TEMPERATURA Y PROXIMAMENTE LONGITUD Y PESO
# by: Alvaro

def menu_temp():
    # Devuelve el menú como string para imprimirlo
    return (
        "1 - Celsius a Fahrenheit\n"
        "2 - Fahrenheit a Celsius\n"
        "3 - Celsius a Kelvin\n"
        "4 - Kelvin a Celsius\n"
        "5 - Fahrenheit a Kelvin\n"
        "6 - Kelvin a Fahrenheit\n"
        "7 - Salir y cancelar operacion\n"
    )

nombre_usuario = input("Hola!, por favor ingresa tu nombre: ")
print(f"Buenas! {nombre_usuario}, soy un programa que convierte temperatura")

while True:
    print(menu_temp())  # Siempre muestra el menú al inicio

    opcion = input("Ingresa el número de la opción que deseas convertir: ")

    if opcion == "1":
        c_f = float(input("Ingresa los grados Celsius: "))
        resultado = (c_f * 9/5) + 32
        print(f"Aproximadamente {c_f} Celsius son {resultado:.2f} Fahrenheit.")

    elif opcion == "2":
        f_c = float(input("Ingresa los grados Fahrenheit: "))
        resultado = (f_c - 32) * 5/9
        print(f"{f_c} Fahrenheit son aproximadamente {resultado:.2f} Celsius.")

    elif opcion == "3":
        c_k = float(input("Ingresa los grados Celsius: "))
        resultado = c_k + 273.15
        print(f"Aproximadamente {c_k} Celsius son {resultado:.2f} Kelvin.")

    elif opcion == "4":
        k_c = float(input("Ingresa los grados Kelvin: "))
        resultado = k_c - 273.15
        print(f"{k_c} Kelvin son aproximadamente {resultado:.2f} Celsius.")

    elif opcion == "5":
        f_k = float(input("Ingresa los grados Fahrenheit: "))
        resultado = (f_k + 459.67) * 5/9
        print(f"{f_k} Fahrenheit son aproximadamente {resultado:.2f} Kelvin.")

    elif opcion == "6":
        k_f = float(input("Ingresa los grados Kelvin: "))
        resultado = k_f * 9/5 - 459.67
        print(f"{k_f} Kelvin son aproximadamente {resultado:.2f} Fahrenheit.")

    elif opcion == "7":
        print("Gracias por usar este bot :)")
        break

    else:
        print("Opción no válida. Intenta de nuevo.")

    # Preguntar al usuario si desea repetir
    otra = input("¿Deseas convertir otra cosa? (y/n): ")
    if otra.strip().lower() != "y":
        print("Gracias por usar el bot :)")
        break
