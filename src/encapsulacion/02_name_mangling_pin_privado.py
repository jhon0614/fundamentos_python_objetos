class CuentaBancaria:
    def __init__(self, titular, saldo_inicial, pin):
        self._titular = titular
        self._saldo = saldo_inicial
        self.__pin = pin

    def validar_pin(self, pin_ingresado):
        return self.__pin == pin_ingresado


cuenta = CuentaBancaria("Ana García", 1000, "1234")

try:
    print(cuenta.__pin)
except AttributeError as e:
    print(f"Error: {e}")

# Funciona, pero requiere conocer el mecanismo interno:
print(cuenta._CuentaBancaria__pin)  # 1234
