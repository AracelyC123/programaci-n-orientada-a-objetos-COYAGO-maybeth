from mascota import Mascota


def registrar_mascota(numero):
    """Solicita datos y construye un objeto Mascota."""
    print(f"Registro de la mascota {numero}")
    nombre = input("Ingrese el nombre: ").strip()
    especie = input("Ingrese la especie: ").strip()
    edad = int(input("Ingrese la edad en anos: "))
    return Mascota(nombre, especie, edad)


def main():
    # Se crean dos objetos independientes de la clase Mascota.
    mascota_1 = registrar_mascota(1)
    mascota_2 = registrar_mascota(2)

    # Se ejecutan los dos metodos para cada objeto.
    for mascota in (mascota_1, mascota_2):
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()