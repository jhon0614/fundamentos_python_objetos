class Persona:
    def __init__(self, nombre, edad):
        self._nombre = nombre
        self._edad = edad

    def get_nombre(self):
        return self._nombre

    def set_nombre(self, nuevo_nombre):
        if isinstance(nuevo_nombre, str) and len(nuevo_nombre) > 0:
            self._nombre = nuevo_nombre
        else:
            raise ValueError("El nombre debe ser una cadena no vacía")

    def get_edad(self):
        return self._edad

    def set_edad(self, nueva_edad):
        if isinstance(nueva_edad, int) and 0 <= nueva_edad <= 120:
            self._edad = nueva_edad
        else:
            raise ValueError("La edad debe ser un entero entre 0 y 120")


ana = Persona("Ana López", 29)

print(ana.get_nombre())
print(ana.get_edad())

ana.set_nombre("Ana María López")
ana.set_edad(30)

print(ana.get_nombre())
print(ana.get_edad())

try:
    ana.set_edad(-5)
except ValueError as e:
    print(f"Error: {e}")
