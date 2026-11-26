class Zona:

    """
        La clase Zona representa las distintas zonas disponibles en el sistema para realizar los envíos. En esta se almacena el nombre, una descripción
        estado de la zona, valor por kilogramo para los envíos en dicha zona y dias hábiles de entrega; siendo estos atributos opcionales. Esta clase contempla
        dos métodos: registrar_zona y actualizar_zona

        ATRIBUTOS:

        nombre: Nombre de la zona
        descripcion: Descripció de la zona
        activa: Valor deverdad correspondiente al estado de la zona.
        Si es True la zona está activa, si es False la zona no está activa
        valor_por_kg_estandar: Valor por kilogramo en la zona para los envíos de tipo estándar
        dias_habiles_estandar: Días hábiles de entrega en la zona para los envíos de tipo estándar
        valor_por_kg_express: Valor por kilogramo en la zona para los envíos de tipo express
        dias_habiles_estandar: Días hábiles de entrega en la zona para los envíos de tipo express

        Autor: Alex Ramos

        Fecha de creación: 17/10/2026

    """

    #Atributos
    nombre:str;
    descripcion:str;
    activa:bool;
    valor_por_kg_estandar:float;
    dias_habiles_estandar:int;
    valor_por_kg_express:float;
    dias_habiles_express:int

    # Método constructor de la clase
    def __init__(self):
        self.nombre = ""
        self.descripcion = ""
        self.activa = True
        self.valor_por_kg_estandar = 0.0
        self.dias_habiles_estandar = 0
        self.valor_por_kg_express = 0.0
        self.dias_habiles_express = 0


    def registrar_zona(self) -> None:

        """
            El método para registrar zona pregunta al administrador por los datos de la zona y luego los guarda en los atributos de dicha zona

            Autor: Ashley Zapata

            Fecha de creación: 17/10/2026

        """

        self.nombre = input("Ingrese el nombre de la zona: ")
        self.descripcion = input("Ingrese la descripcion de la zona: ")

        while(True):
            try:
                self.valor_por_kg_estandar = float(input("Ingrese el valor por kilogramo de la zona para envíos estándar: "))
                if(self.valor_por_kg_estandar > 0):
                    break
                else:
                    print("Error: debe ingresar un valor positivo")
            except:
                print("Tipo de dato incorrecto. Ingrese el valor nuevamente")

        while(True):
            try:
                self.dias_habiles_estandar = int(input("Ingrese los días habiles de la zona para envíos estándar: "))
                if(self.dias_habiles_estandar >= 0):
                    break
                else:
                    print("Error: debe ser un valor no negativo")

            except:
                print("Tipo de dato incorrecto. Ingrese el valor nuevamente")

        while(True):
            try:
                self.valor_por_kg_express = float(input("Ingrese el valor por kilogramo de la zona para envíos express: "))
                if(self.valor_por_kg_express > 0):
                    break
                else:
                    print("Error: debe ser un valor positivo")
            except:
                print("Tipo de dato incorrecto. Ingrese el valor nuevamente")

        while(True):
            try:
                self.dias_habiles_express = int(input("Ingrese los días habiles de la zona para envíos express: "))
                if(self.dias_habiles_express >= 0):
                    break
                else:
                    print("Debe ser un valor no negativo")
            except:
                print("Tipo de dato incorrecto. Ingrese el valor nuevamente")



    def actualizar_zona(self):

        """
            El método para actualizar zona pregunta al administrador que atributo en específico de la zona desea actualizar,
            y luego guarda los nuevos datos suministrados por este en el atributo elegido por el administrador

            Autor: Alex Ramos
            
            Fecha de creación: 18/10/2026

        """

        resp:str = ""

        while(resp != "si"):
            while True:
                try:
                    opc:int = int(input("\nElija opción a actualizar: \n1.Actualizar mombre \n2.Actualizar descripción \n3.Activar \n4.Inactivar \n5.Actualizar valor por kilogramo para envíos estándar \n6.Actualizar los días habiles para envíos estándar \n7.Actualizar valor por kilogramo para envíos express \n8.Actualizar los días habiles para envíos express \n9.Salir\n"))
                    break
                except:
                    print("Tipo de dato incorrecto")

            match (opc):
                case 1:
                    self.nombre = input("Ingrese el nuevo nombre de la zona: ")
                case 2:
                    self.descripcion = input("Ingrese la nueva descripción de la zona: ")
                case 3:
                    self.activa = True
                    print("Zona activa")
                case 4:
                    self.activa = False
                    print("Zona inactiva")
                case 5:
                    while(True):
                        try:
                            self.valor_por_kg_estandar = float(input("Ingrese el valor por kilogramo de la zona para envíos estándar: "))
                            if(self.valor_por_kg_estandar > 0):
                                break
                            else:
                                print("Error: debe ingresar un valor positivo")
                        except:
                            print("Tipo de dato incorrecto. Ingrese el valor nuevamente")
                case 6:
                    while(True):
                        try:
                            self.dias_habiles_estandar = int(input("Ingrese los días habiles de la zona para envíos estándar: "))
                            if(self.dias_habiles_estandar >= 0):
                                break
                            else:
                                print("Error: debe ser un valor no negativo")

                        except:
                            print("Tipo de dato incorrecto. Ingrese el valor nuevamente")
                case 7:
                    while(True):
                        try:
                            self.valor_por_kg_express = float(input("Ingrese el valor por kilogramo de la zona para envíos express: "))
                            if(self.valor_por_kg_express > 0):
                                break
                            else:
                                print("Error: debe ser un valor positivo")
                        except:
                            print("Tipo de dato incorrecto. Ingrese el valor nuevamente")
                case 8:
                    while(True):
                        try:
                            self.dias_habiles_express = int(input("Ingrese los días habiles de la zona para envíos express: "))
                            if(self.dias_habiles_express >= 0):
                                break
                            else:
                                print("Debe ser un valor no negativo")
                        except:
                            print("Tipo de dato incorrecto. Ingrese el valor nuevamente")
                case 9:
                    resp = input("¿Desea salir? (si/no): ")
                    resp = resp.lower()
                case _:
                    print("Opción no disponible. Vuelva a intentarlo ")