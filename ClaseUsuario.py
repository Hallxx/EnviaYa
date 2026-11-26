class Usuario:

    """
        La clase Usuario representa los 4 usuarios que existen (cliente, mensajero, operador de bodega, administrador),
        y guarda la información de estos; su nombre, documento, tipo de usuario, correo, teléfono, dirección, contraseña,
        siendo estos opcionales y además únicamente para los usuarios de tipo mensajero la placa del vehiculo, zona en la
        que atiende, cantidad de envíos asignados y cantidad de entregas exitosas


        ATRIBUTOS:
        
        nombre: Nombre del usuario
        id_usuario: Documento del usuario, el cual permite la autenticación
        correo: Correo electrónico del usuario
        telefono: Número de teléfono del usuario
        direccion: Dirección del usuario
        contrasenna: Contraseña del usuario, la cual permite la autenticación
        placa_vehiculo: PLaca del vehiculo para el usuario de tipo mensajero
        zona_atiende: Zona en la cual atiende el usuario de tipo mensajero
        cant_envas: Cantidad de envíos asignados para el usuario de tipo mensajero
        cantidad_entregas_exitosas: Cantidad de entregas exitosas para el usuario de tipo mensajero.
        Esta cantidad es en un mes y año especifico, usada en el método generar_reporte_mensajeros_mas_exitosos
        de la clase AppEnviaYa

        CONSTANTES:

        PERFIL_CLIENTE: Contiene la constante que identifica a un usuario con perfil de tipo cliente
        PERFIL_MENSAJERO: Contiene la constante que identifica a un usuario con perfil de tipo mensajero
        PERFIL_OPERADOR: Contiene la constante que identifica a un usuario con perfil de tipo operador de bodega
        PERFIL_ADMINISTRADOR: Contiene la constante que identifica a un usuario con perfil de tipo administrador

        Autor: Ian Forero

        Fecha de creación: 17/10/2026

    """

    # Atributos
    nombre:str
    id_usuario:int
    tipo_usuario:int
    correo:str
    telefono:int
    direccion:str
    contrasenna:str
    placa_vehiculo:str
    zona_atiende:str
    cant_envas:int
    cantidad_entregas_exitosas:int

    # Constantes
    PERFIL_CLIENTE = 1
    PERFIL_MENSAJERO = 2
    PERFIL_OPERADOR = 3
    PERFIL_ADMINISTRADOR = 4

    #Tipo usuario: (1.Cliente, 2.Mensajero, 3.Operador de bodega, 4.Administrador)

    # Método constructor de la clase
    def __init__(self,nombre,id_usuario,tipo_usuario,correo,telefono,direccion,contrasenna,placa_vehiculo="",zona_atiende="", cant_envas = 0, cantidad_entregas_exitosas=0):
        self.nombre= nombre
        self.id_usuario = id_usuario
        self.tipo_usuario = tipo_usuario
        self.correo = correo
        self.telefono = telefono
        self.direccion = direccion
        self.contrasenna = contrasenna

        #Atributos correspondientes especialmente al usuario de tipo Mensajero
        self.placa_vehiculo = placa_vehiculo
        self.zona_atiende = zona_atiende
        self.cant_envas = cant_envas
        self.cantidad_entregas_exitosas = cantidad_entregas_exitosas

    def mostrar_informacion_usuario (self):

        """
            Este método muestra la información correspondiente a un usuario

            Autor: Alex Ramos
            
            Fecha de creación: 19/11/2026
        """

        print(f"\nNombre: {self.nombre}")
        print(f"Documento: {self.id_usuario}")

        if (self.tipo_usuario == self.PERFIL_CLIENTE):
            print("Tipo de usuario: Cliente")
        elif(self.tipo_usuario == self.PERFIL_MENSAJERO):
            print("Tipo de usuario: Mensajero")
        elif(self.tipo_usuario == self.PERFIL_OPERADOR):
            print("Tipo de usuario: Operador de bodega")
        elif(self.tipo_usuario == self.PERFIL_ADMINISTRADOR):
            print("Tipo de usuario: Aministrador")

        print(f"Correo: {self.correo}")
        print(f"Teléfono: {self.telefono}")
        print(f"Dirección: {self.direccion}")
        print(f"Contraseña: {self.contrasenna}")

        if (self.placa_vehiculo.strip() != ""):
            print(f"Placa del vehículo: {self.placa_vehiculo}")

        if (self.zona_atiende.strip() != ""):
            print(f"Zona en la que atiende: {self.zona_atiende}")

        if (self.tipo_usuario == self.PERFIL_MENSAJERO):
            print(f"Cantidad de envíos asignados: {self.cant_envas}")

    #Ash: Método para lo de actualizar datos
    def actualizar_usuario(self, lista_zonas) -> None:

        """
            Este método actualiza la información correspondiente a un usuario

            PARAMS
                lista_zonas = Arreglo de zonas del sistema
                
            Autor: Ashley Zapata
            
            Fecha de creación: 22/11/2026
        """

        resp = ""
        while (resp != "si"):
            while True:
                try:
                    if self.tipo_usuario == self.PERFIL_MENSAJERO:
                        opc = int(input("Elija el dato para actualizar:\n1.Nombre\n2.Correo\n3.Teléfono\n4.Dirección\n5.Contraseña\n6.Placa\n7.Zona que atiende\n8.Salir\n"))
                    else:
                        opc = int(input("Elija el dato para actualizar:\n1.Nombre\n2.Correo\n3.Teléfono\n4.Dirección\n5.Contraseña\n6.Salir\n"))
                    break
                except:
                    print("TIpo de dato incorrecto")

            if self.tipo_usuario == self.PERFIL_MENSAJERO:
                match (opc):
                    case 1:
                        self.nombre = input("Ingrese el nuevo nombre del usuario: ")
                    case 2:
                        self.correo = input("Ingrese el nuevo correo del usuario: ")
                    case 3:
                        while True:
                            try:
                                self.telefono = int(input("Ingrese el nuevo teléfono del usuario: "))
                                if self.telefono >0:
                                    break
                                else:
                                    print("El teléfono debe ser un número positivo")
                            except:
                                print("Tipo de dato incorrecto")
                    case 4:
                        self.direccion = input("Ingrese la nueva dirección del usuario: ")
                    case 5:
                        self.contrasenna = input("Ingrese la nueva constraseña: ")
                    case 6:
                        self.placa_vehiculo = input("Ingrese la nueva placa del vehículo: ")
                    case 7:
                        noencuentra = True
                        while (noencuentra):
                            nuevazona = input("Ingrese el nombre de la nueva zona que atiende: ")
                            for i in range(len(lista_zonas)):
                                if lista_zonas[i] != None:
                                    if lista_zonas[i].nombre.lower() == nuevazona.lower():
                                        self.zona_atiende = lista_zonas[i].nombre
                                        noencuentra = False
                                        break
                            if (noencuentra):
                                print("Zona no encontrada")
                    case 8:
                        salir = input('Digite "si" para salir: ')
                        resp = salir.lower()
                    case _:
                        print("Debe ingresar una opción disponible")

            else:
                match (opc):
                    case 1:
                        self.nombre = input("Ingrese el nuevo nombre del usuario: ")
                    case 2:
                        self.correo = input("Ingrese el nuevo correo del usuario: ")
                    case 3:
                        while True:
                            try:
                                self.telefono = int(input("Ingrese el nuevo teléfono del usuario: "))
                                if self.telefono >0:
                                    break
                                else:
                                    print("El teléfono debe ser un número positivo")
                            except:
                                    print("Tipo de dato incorrecto")
                    case 4:
                        self.direccion = input("Ingrese la nueva dirección del usuario: ")
                    case 5:
                        self.contrasenna = input("Ingrese la nueva constraseña: ")
                    case 6:
                        salir = input('Digite "si" para salir: ')
                        resp = salir.lower()
                    case _:
                        print("Debe ingresar una opción disponible")




