#Realizado: por Soranys Yubiuri Gubanoff Vargas
#Instructor: Fernando Rojas Rojas 
# Constantes
LIMITE_BONO = 5000
MESES = ["enero", "febrero", "marzo", "abril"]

# Variables y estructuras de datos
VENTAS_POR_MES = {
    "enero": 1500,
    "febrero": 2200,
    "marzo": 1800,
}

def solicitar_datos():
    """Solicita el nombre y las ventas del vendedor."""
    nombre_vendedor = input("Ingrese su nombre: ")

    try:
        ventas_abril = float(input("Ingrese las ventas de abril: "))
    except ValueError:
        print("Entrada inválida, usando 0.")
        ventas_abril = 0.0

    return nombre_vendedor, ventas_abril

def agregar_ventas(datos_actuales, mes, monto):
    """Agrega una venta a un mes específico."""
    datos_actuales[mes] = monto
    return datos_actuales

def revisar_bono(total_ventas, limite):
    """Calcula si el vendedor califica para bono."""
    if total_ventas >= limite:
        return total_ventas / limite

    return 0

# Ejecución principal
continuar = True

while continuar:
    vendedor, ventas_abril = solicitar_datos()
    VENTAS_POR_MES = agregar_ventas(VENTAS_POR_MES, "abril", ventas_abril)

    ventas_array = [VENTAS_POR_MES[mes] for mes in MESES]
    total_anual = sum(ventas_array)
    bono = revisar_bono(total_anual, LIMITE_BONO)

    print(f"\nResumen de ventas para {vendedor}:")
    for mes in MESES:
        print(f"- {mes}: {VENTAS_POR_MES[mes]}")

    print(f"Total anual: {total_anual}")

    if bono > 0:
        print(f"¡Felicidades! Gana un bono de: {bono}")
    elif total_anual == LIMITE_BONO:
        print("Casi alcanzas el bono, sigue así.")
    else:
        print("Siga esforzándose para el bono.")

    respuesta = input("\n¿Desea realizar otra consulta? (s/n): ").strip().lower()
    continuar = respuesta == "s"

print("Gracias por usar el programa.")