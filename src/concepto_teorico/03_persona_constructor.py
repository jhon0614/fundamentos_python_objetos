class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

ana = Persona("Ana García", 28)
juan = Persona("Juan López", 35)

print(ana.nombre)
print(juan.edad)
