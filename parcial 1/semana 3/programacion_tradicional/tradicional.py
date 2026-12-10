def registrar_mascota():
    """Solicita los datos de una mascota y los devuelve por separado."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota en años: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra los datos recibidos sin utilizar clases ni objetos."""
    unidad = "año" if edad == 1 else "años"
    print("\n--- Información de la mascota ---")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} {unidad}")


def main():
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()
