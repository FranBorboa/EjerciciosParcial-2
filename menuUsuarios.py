nombre = []
edad = []
correo = []
contrasena = []

while True:
    print("Bienvenidos al sistema de registro de usuarios")
    print("--------MENÚ PRINCIPAL--------")
    print("1. Registrar usuario")
    print("2. Ver información del usuario")
    print("3. Borrar información del usuario")
    print("4. Modificar información del usuario")
    print("5. Salir")
    print("------------------------------")
    opcion = int(input("Selecciona una opción: "))

    match opcion:

        case 1:
            nombre.append(input("Ingresa tu nombre"))
            edad.append(input("Ingresa tu edad"))
            correo.append(input("Ingresa tu correo"))
            contrasena.append(input("Ingresa tu contraseña"))
            
        case 2:
            print("Lista de usuarios registrados")
