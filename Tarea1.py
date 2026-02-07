# Clase Persona que representa a una persona dentro del directorio
class Persona:
    # Constructor de la clase
    def __init__(self, identificador, Nombre, PrimerApellido, edad, sexo, loggin, Notelefonico, correo):
        self.identificador = identificador
        self.Nombre = Nombre
        self.PrimerApellido = PrimerApellido
        self.edad = edad
        self.sexo = sexo
        self.loggin = loggin
        self.Notelefonico = Notelefonico
        self.correo = correo

    # Método que define cómo se muestra el objeto cuando se imprime
    def __str__(self):
        return f"{self.identificador} | {self.Nombre} | {self.PrimerApellido} | {self.edad} | {self.sexo} | {self.loggin} | {self.Notelefonico} | {self.correo}"


# Lista que almacena los objetos Persona
directorio = []

# Personas iniciales agregadas al directorio
directorio.append(Persona(1, "Alfredo", "Cruz", 17, "H", 2025630924, 1234567890, "aereorex@gmail.com"))
directorio.append(Persona(2, "Maria", "Gonzalez", 25, "M", 2025630925, 1234567891, "mariagonzalez@gmail.com"))
directorio.append(Persona(3, "Juan", "Perez", 30, "H", 2025630926, 1234567892, "juanperez@gmail.com"))

# Conjunto de opciones válidas del menú
opciones = {1, 2, 3, 4, 5, 6}

# Ciclo principal del programa
while True:
    switch = int(input(
        "\nIngrese una opción:\n"
        "1. Consultar\n"
        "2. Agregar\n"
        "3. Editar\n"
        "4. Eliminar\n"
        "5. Buscar\n"
        "6. Salir\n"
        "> "
    ))

    # Validación de opción
    if switch not in opciones:
        print("Opción inválida")
        continue

    # Opción 1: Consultar todas las personas
    if switch == 1:
        print("\n--- Directorio ---")
        for persona in directorio:
            print(persona)

    # Opción 2: Agregar una nueva persona
    elif switch == 2:
        print("\nIngrese los datos de la persona:")
        identificador = int(input("ID: "))
        Nombre = input("Nombre: ")
        PrimerApellido = input("Primer Apellido: ")
        edad = int(input("Edad: "))
        sexo = input("Sexo: ")

        # Validación para que el loggin no se repita
        while True:
            loggin = int(input("Loggin: "))
            existe = False
            for persona in directorio:
                if persona.loggin == loggin:
                    print("El loggin ya existe, favor de ingresar uno válido")
                    existe = True
                    break
            if not existe:
                break

        Notelefonico = int(input("Número Telefónico: "))

        # Validación para que el correo no se repita
        while True:
            correo = input("Correo: ")
            existe = False
            for persona in directorio:
                if persona.correo.lower() == correo.lower():
                    print("El correo ya existe, ingrese uno diferente")
                    existe = True
                    break
            if not existe:
                break

        # Se agrega la persona al directorio
        directorio.append(
            Persona(identificador, Nombre, PrimerApellido, edad, sexo, loggin, Notelefonico, correo)
        )
        print("Persona agregada correctamente")

    # Opción 3: Editar (no implementada)
    elif switch == 3:
        print("Opción Editar (pendiente)")

    # Opción 4: Eliminar persona por ID
    elif switch == 4:
        print("Digite el identificador del sujeto a eliminar")
        identificador = int(input("Identificador: "))
        for persona in directorio:
            if persona.identificador == identificador:
                directorio.remove(persona)
                print("Persona eliminada correctamente")
                break
        else:
            print("Persona no encontrada")

    # Opción 5: Buscar persona por loggin
    elif switch == 5:
        print("Ingrese el loggin de la persona a buscar")
        loggin = int(input("Loggin: "))
        for persona in directorio:
            if persona.loggin == loggin:
                print("Persona encontrada:\n", persona)
                break
        else:
            print("Persona no encontrada")

    # Opción 6: Salir del programa
    elif switch == 6:
        print("Saliendo del programa...")
        break
