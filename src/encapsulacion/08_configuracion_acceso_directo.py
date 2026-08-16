class ConfiguraciónSimple:
    def __init__(self):
        self.modo_debug = False
        self.max_conexiones = 100
        self.tiempo_espera = 30


config = ConfiguraciónSimple()
print(config.modo_debug)
print(config.max_conexiones)
print(config.tiempo_espera)
