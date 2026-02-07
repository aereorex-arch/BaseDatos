class Persona:
    def _init_(self,identificador, Nombre, PrimerApellido, edad, sexo, loggin, Notelefonico, correo):
        self.identificador = identificador
        self.Nombre = Nombre
        self.PrimerApellido = PrimerApellido
        self.edad = edad
        self.sexo = sexo
        self.loggin = loggin
        self.Notelefonico = Notelefonico
        self.correo = correo

    def _str_(self):
        return f"{self.identificador} | {self.Nombre} | {self.PrimerApellido} | {self.edad} | {self.sexo} | {self.loggin} | {self.Notelefonico} | {self.correo}"


directorio = []
directorio.append(Persona(1,"Alfredo", "Cruz", 17, "H", 2025630924, 1234567890, "aereorex@gmail.com"))
directorio.append(Persona(2,"Maria", "Gonzalez", 25, "M", 2025630925, 1234567891, "mariagonzalez@gmail.com"))
directorio.append(Persona(3,"Juan", "Perez", 30, "H", 2025630926, 1234567892, "juanperez@gmail.com"))

opciones = {1, 2, 3, 4, 5, 6}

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

    if switch not in opciones:
        print("Opción inválida")
        continue

    if switch == 1:
        print("\n--- Directorio ---")
        for persona in directorio:
            print(persona)

    elif switch == 2:
        print("\nIngrese los datos de la persona:")
        identificador = int(input("ID: "))
        Nombre = input("Nombre: ")
        PrimerApellido = input("Primer Apellido: ")
        edad = int(input("Edad: "))
        sexo = input("Sexo: ")
        """ loggin = int(input("Loggin: ")) """
        while True:
            loggin = int(input("Loggin: "))
            existe = False
            for persona in directorio:
                if persona.loggin == loggin:
                    print("El logging ya existe, favor de ingresar uno valido")
                    existe = True
                    break
            if not existe:
                break

        Notelefonico = int(input("Número Telefónico: "))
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

        directorio.append(
            Persona(identificador, Nombre, PrimerApellido, edad, sexo, loggin, Notelefonico, correo)
        )
        print("Persona agregada correctamente")

    elif switch == 3:
        print("Opción Editar (pendiente)")

    elif switch == 4:
        print("Opción Eliminar")
        print("Digite el identificador del sujeto a eliminar ")
        identificador = int(input("identificador: "))
        for persona in directorio:
            if persona.identificador == identificador:
                directorio.remove(persona)
                print("Persona eliminada correctamente")
                break
        else:
            print("Persona no encontrada")
    elif switch == 5:
        print("opcion Buscar\n ingrese el logging de la persona a buscar\n")
        loggin = int(input("loggin:"))
        for persona in directorio: 
            if persona.loggin == loggin:
                print("persona encontrada\n", persona)
                break
        else:
            print("Persona no encontrada")
    elif switch == 6:
        print("Saliendo del programa...")
        break