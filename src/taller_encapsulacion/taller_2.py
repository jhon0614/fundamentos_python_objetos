class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self._titular = titular
        self._saldo = saldo

    @property
    def titular(self):
        return self._titular

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor): 
        if valor < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = valor

    def depositar(self, cantidad):
        if cantidad > 0:
            self._saldo += cantidad
            return True
        return False

    def retirar(self, cantidad):
        if self._saldo >= cantidad:
            self._saldo -= cantidad
            return True
        return False

Jhon = CuentaBancaria("Jhon", 1000)
print(f"resultado del deposito: {Jhon.depositar(500)}")
print(f"saldo actual: {Jhon.saldo}")
print(f"resultado del retiro: {Jhon.retirar(2000)}")
print(f"saldo actual: {Jhon.saldo}")
print(f"resultado del deposito: {Jhon.depositar(-500)}")