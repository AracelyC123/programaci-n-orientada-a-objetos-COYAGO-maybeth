class Mascota:
    """Representa una mascota y las acciones relacionadas con ella."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Presenta los atributos de esta mascota de forma organizada."""
        unidad = "año" if self.edad == 1 else "años"
        print(f"\n--- Información de {self.nombre} ---")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} {unidad}")

    def hacer_sonido(self):
        """Muestra un sonido representativo según la especie."""
        sonidos = {
            "perro": "¡Guau!",
            "gato": "¡Miau!",
            "ave": "¡Pío!",
        }
        sonido = sonidos.get(self.especie.strip().lower(), "hace un sonido")
        print(f"{self.nombre} dice: {sonido}")
