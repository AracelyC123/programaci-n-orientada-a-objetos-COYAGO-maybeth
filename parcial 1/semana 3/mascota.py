class Mascota:
    """Representa una mascota y sus operaciones principales."""

    def __init__(self, nombre, especie, edad):
        # Cada objeto conserva los datos de una mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los atributos de esta mascota."""
        print("\n--- INFORMACION DE LA MASCOTA ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "anos")

    def hacer_sonido(self):
        """Muestra un sonido común según la especie."""
        sonidos = {"perro": "guau", "gato": "miau", "ave": "pio"}
        sonido = sonidos.get(self.especie.lower(), "un sonido caracteristico")
        print(f"{self.nombre} hace {sonido}.")