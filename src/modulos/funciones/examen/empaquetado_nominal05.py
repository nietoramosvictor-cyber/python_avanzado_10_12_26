def generar_perfil_usuario(**kwargs) -> str:
    perfil = ""
    for clave, valor in kwargs.items():
        perfil += f"{clave}: {valor}, "
    return perfil.rstrip(", ")

print(generar_perfil_usuario(nombre="Ana", edad=20, pais="Peru", profesion="Estudiante"))