class Automovil:
    def __init__(self, marca, modelo, anio, kilometraje=0):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.kilometraje = kilometraje

    def mostrar_informacion(self):
        print(f"{self.marca} {self.modelo} ({self.anio}) - {self.kilometraje} km")

    def conducir(self, kilometros):
        if kilometros <= 0:
            print("La distancia debe ser mayor que cero.")
            return

        self.kilometraje += kilometros
        print(f"Se recorrieron {kilometros} km en el {self.marca} {self.modelo}.")


automovil_1 = Automovil("Toyota", "Corolla", 2020, 35000)
automovil_2 = Automovil("Chevrolet", "Spark", 2018, 52000)

automovil_1.mostrar_informacion()
automovil_1.conducir(120)
automovil_1.mostrar_informacion()

automovil_2.mostrar_informacion()
automovil_2.conducir(80)
automovil_2.mostrar_informacion()