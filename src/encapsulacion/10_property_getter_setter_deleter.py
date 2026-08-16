class Persona:
    def __init__(self, nombre):
        self._nombre = nombre
        self._amigos = []

    @property
    def nombre(self):
        """Obtiene el nombre de la persona."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        """Establece el nombre de la persona."""
        if not isinstance(valor, str) or not valor:
            raise ValueError("El nombre debe ser una cadena no vacía")
        self._nombre = valor

    @property
    def amigos(self):
        """Obtiene una copia de la lista de amigos."""
        return self._amigos.copy()

    @amigos.deleter
    def amigos(self):
        """Elimina todos los amigos."""
        self._amigos = []
        print("Lista de amigos eliminada")


p = Persona("Carlos")

print(p.nombre)

p.nombre = "Carlos Rodríguez"
print(p.nombre)

amigos = p.amigos
amigos.append("Ana")
print(p.amigos)

del p.amigos
