class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

juan = Persona("Juan")
juan.edad = 30
juan.profesion = "Ingeniero"
print(f"{juan.nombre} tiene {juan.edad} años y es {juan.profesion}")
