def crear_validador_limite(limite_maximo: int):
    def validar(numero):
        return True if numero <= limite_maximo else False
    return validar

validador_100 = crear_validador_limite(100)
print(validador_100(50))
print(validador_100(100))
print(validador_100(150))