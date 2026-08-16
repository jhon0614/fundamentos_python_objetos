class Vehiculo:
    def __init__(self, marca, modelo):
        self._marca = marca
        self.__modelo = modelo


class Coche(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self._puertas = puertas

    def info(self):
        print(f"Marca: {self._marca}")

        try:
            print(f"Modelo: {self.__modelo}")
        except AttributeError:
            print("No se puede acceder a __modelo desde la subclase")


coche = Coche("Toyota", "Corolla", 4)
coche.info()
