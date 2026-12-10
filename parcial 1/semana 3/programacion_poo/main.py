from mascota import Mascota


def solicitar_edad(numero_mascota):
    """Solicita una edad entera no negativa."""
    while True:
        try:
            edad = int(input(f"Edad de la mascota {numero_mascota}: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            return edad
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")


def crear_mascota(numero_mascota):
    """Solicita los datos y crea un objeto Mascota."""
    print(f"\nIngrese los datos de la mascota {numero_mascota}:")
    nombre = input("Nombre: ").strip()
    especie = input("Especie: ").strip()
    edad = solicitar_edad(numero_mascota)
    return Mascota(nombre, especie, edad)


def main():
    # Cada variable contiene un objeto independiente de la clase Mascota.
    mascotas = [crear_mascota(1), crear_mascota(2)]

    # Se invocan los métodos de cada objeto para mostrar sus comportamientos.
    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
