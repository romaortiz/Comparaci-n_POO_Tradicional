# Programa en Programación Orientada a Objetos (POO)
# Cálculo del promedio semanal de temperaturas

class ClimaDiario:
    """
    Clase que representa la información del clima semanal.
    """

    def __init__(self):
        # Encapsulamiento: atributo privado
        self.__temperaturas = []

    def ingresar_temperaturas(self):
        """
        Método para ingresar las temperaturas de 7 días.
        """
        for dia in range(1, 8):
            temp = float(input(f"Ingrese la temperatura del día {dia}: "))
            self.__temperaturas.append(temp)

    def calcular_promedio(self):
        """
        Método que calcula el promedio semanal de temperaturas.
        """
        return sum(self.__temperaturas) / len(self.__temperaturas)


# Uso de la clase
clima = ClimaDiario()
clima.ingresar_temperaturas()
promedio = clima.calcular_promedio()

print(f"\nEl promedio semanal de temperatura es: {promedio:.2f}°C")
