class Automovil:
    """Representa un automóvil con sus datos básicos y acciones."""

    def __init__(self, marca, modelo, anio):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio

    def mostrar_informacion(self):
        """Muestra los atributos del automóvil."""
        print(f"Automóvil: {self.marca} {self.modelo} ({self.anio})")

    def arrancar(self):
        """Simula el encendido del automóvil."""
        print(f"El {self.marca} {self.modelo} está encendido.")


def main():
    # Se crean dos objetos distintos a partir de la clase Automovil.
    automovil_1 = Automovil("Toyota", "Corolla", 2022)
    automovil_2 = Automovil("Chevrolet", "Spark", 2020)

    # Cada objeto utiliza los métodos definidos en la clase.
    for automovil in (automovil_1, automovil_2):
        automovil.mostrar_informacion()
        automovil.arrancar()
        print()


if __name__ == "__main__":
    main()
