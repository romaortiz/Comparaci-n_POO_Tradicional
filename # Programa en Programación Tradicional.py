# Programa en Programación Tradicional
# Cálculo del promedio semanal de temperaturas

def ingresar_temperaturas():
    """
    Función para ingresar las temperaturas de 7 días.
    Retorna una lista con las temperaturas ingresadas.
    """
    temperaturas = []
    for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura del día {dia}: "))
        temperaturas.append(temp)
    return temperaturas


def calcular_promedio(temperaturas):
    """
    Función que calcula el promedio de una lista de temperaturas.
    """
    return sum(temperaturas) / len(temperaturas)


def main():
    """
    Función principal que coordina la ejecución del programa.
    """
    temps = ingresar_temperaturas()
    promedio = calcular_promedio(temps)
    print(f"\nEl promedio semanal de temperatura es: {promedio:.2f}°C")


# Ejecución del programa
main()
