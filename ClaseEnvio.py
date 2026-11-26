import numpy as np
import datetime as dt
import math
from ClaseHistorial import Historial
from ClaseZona import Zona
from ClaseUsuario import Usuario
from datetime import date

class Envio:

    """
        La clase Envio representa cada envío en el sistema. Aquí se almacenan los datos solicitados del destinatario y del paquete, un cliente, un mensajero
        los historiales y una zona asociada; siendo todos estos opcionales. Esta clase contempla un método registrar_envio

        ATRIBUTOS:

        peso_paquete: Peso en kilogramos del envío
        tipo_envio: Tipo de envío, ya sea estándar o express
        valor_declarado: Valor declarado del envío
        nombre_destinatario: Nombre del destinatario del envío
        direccion_destinatario: Dirección del destinatario del envío
        ciudad_destinatario: Ciudad del destinatario del envío
        telefono_destinatario: Teléfono del destinatario del envío
        id_destinatario: Número de documento del destinatario del envío
        alto: Altura el envío
        ancho: Anchura del envío
        largo: Largo del envío
        id_envio: Id del envío
        historiales: Arreglo de historiales de la clase Historial
        costo_envio: Costo total del envío
        usa_seguro: Valor de verdad del uso del seguro, True si usa seguro y False si no usa seguro
        costo_transporte: Costo del transporte del envío
        valor_seguro: Costo del seguro del envío en caso de que si cuente con seguro
        cargo_devolucion: Valor del cargo por devolución en caso de que el envío se haya devuelto
        fecha_creacion: Fecha de registro del envío
        fecha_estimada_entrega: Fecha estimada de entrega del envío
        fecha_entrega_realizada: Fecha en que se realizo la entrega en caso de que se haya hecho de manera exitosa la entrega
        fecha_envio_devuelto: Fecha de devolución de envío en caso que se haya devuelto
        cliente: Cliente asociado al envío
        mensajero: Mensajero asociado al envío
        estado: Estado del envío (1.RegistradO,2.RecibidO en bodega,3.En tránsito,4.En reparto,5.Entregado,6.Devuelto, 7.Cancelado)
        num_intentos_fallidos: Número de intentos fallidos del envío
        zona: Zona asociada al envío

        CONSTANTES:

        TIPO_ESTANDAR: Contiene la constante que identifica a un envío de tipo estándar
        TIPO_EXPRESS: Contiene la constante que identifica a un envío de tipo express

        ESTADO_REGISTRADO: Contiene la constante que identifica al estado "Registrado" del envío
        ESTADO_REBICIDO_BODEGA: Contiene la constante que identifica al estado "Recibido en bodega" del envío
        ESTADO_TRANSITO: Contiene la constante que identifica al estado "En tránsito" del envío
        ESTADO_REPARTO: Contiene la constante que identifica al estado "En reparto" del envío
        ESTADO_ENTREGADO: Contiene la constante que identifica al estado "Entregado" del envío
        ESTADO_DEVUELTO: Contiene la constante que identifica al estado "Devuelto" del envío
        ESTADO_CANCELADO: Contiene la constante que identifica al estado "Cancelado" del envío

        Autor: Ian Forero
        Fecha de creación: 17/10/2026

    """

    # Atributos
    peso_paquete:float
    tipo_envio:int
    valor_declarado:float
    nombre_destinatario:str
    direccion_destinatario:str
    ciudad_destinatario:str
    telefono_destinatario:int
    id_destinatario:int
    id_envio:int
    costo_envio:float
    usa_seguro:bool
    costo_transporte:float
    valor_seguro:float
    cargo_devolucion:float
    fecha_creacion:dt.datetime
    fecha_estimada_entrega:dt.datetime
    fecha_entrega_realizada:dt.datetime
    fecha_envio_devuelto:dt.date
    cliente:Usuario
    mensajero:Usuario
    estado:int
    num_intentos_fallidos:int
    zona:Zona

    # Constantes

    # Tipos de envío
    TIPO_ESTANDAR = 1
    TIPO_EXPRESS = 2

    # Estados del envío
    ESTADO_REGISTRADO = 1
    ESTADO_REBICIDO_BODEGA = 2
    ESTADO_TRANSITO = 3
    ESTADO_REPARTO = 4
    ESTADO_ENTREGADO = 5
    ESTADO_DEVUELTO = 6
    ESTADO_CANCELADO = 7

    # Método constructor de la clase
    def __init__(self):
        self.peso_paquete = 0.0
        self.tipo_envio = 0
        self.valor_declarado = 0.0
        self.nombre_destinatario = ""
        self.direccion_destinatario = ""
        self.ciudad_destinatario = ""
        self.telefono_destinatario = 0
        self.id_destinatario = 0
        self.alto = 0.0
        self.ancho = 0.0
        self.largo = 0.0
        self.id_envio = -1
        self.historiales = np.full((3),fill_value= None, dtype=Historial)

        self.costo_envio = 0.0
        self.usa_seguro = False
        self.costo_transporte = 0.0
        self.valor_seguro = 0.0
        self.cargo_devolucion = 0.0
        self.fecha_creacion = dt.date.today()
        self.fecha_estimada_entrega:dt.date = None
        self.fecha_entrega_realizada:dt.date = None
        self.fecha_envio_devuelto:dt.date = None

        self.cliente = None
        self.mensajero = None
        #estado: (1.registrada,2.recibida en bodega,3.en tránsito,4.en reparto,5.entregada,6.devuelta, 7.cancelada)
        self.estado = 0
        self.zona = None
        self.num_intentos_fallidos = 0


    def registrar_envio(self) -> None:

        """
        El método para registrar envío pregunta al cliente por los datos del destinatario y los datos del paquete y
        los guarda en los atributos de dicho envío

        Autor: Ashley Zapata

        Fecha de creación: 17/10/2026

        """

        print("Datos destinatario")
        self.nombre_destinatario = input("Digite el nombre del destinatario: ")
        self.direccion_destinatario = input("Digite la dirección del destinatario: ")
        self.ciudad_destinatario = input("Digite la ciudad del destinatario: ")

        while True:
            try:
                self.telefono_destinatario = int(input("Digite el teléfono del destinatario: "))
                if self.telefono_destinatario > 0:
                    break
                else:
                    print("Error, el numero de telefono debe ser un numero positivo")
            except:
                print("Error, tipo incorrecto de dato")
        print("Datos paquete")

        while True:
            try:
                self.peso_paquete = float(input("Digite el peso real del paquete en kg: "))
                if self.peso_paquete > 0:
                    if self.peso_paquete <= 30:
                        break
                    else:
                        print("Error, no se admiten paquetes con un peso superior a 30kg")
                else:
                    print("Error, el peso del paquete debe ser un valor positivo")
            except:
                print("Error, tipo de dato incorrecto.\n")

        while True:
            while True:
                try:
                    self.ancho = float(input("Digite ancho del paquete en cm: "))
                    if self.ancho > 0:
                        break
                    else:
                        print("Error, el ancho del paquete debe ser un valor positivo")
                except:
                    print("Error, tipo de dato incorrecto.\n")


            while True:
                try:
                    self.alto = float(input("Digite alto del paquete en cm: "))
                    if self.alto > 0:
                        break
                    else:
                        print("Error, el alto del paquete debe ser un valor positivo")
                except:
                    print("Error, tipo de dato incorrecto.\n")


            while True:
                try:
                    self.largo = float(input("Digite largo del paquete en cm: "))
                    if self.largo > 0:
                        break
                    else:
                        print("Error, el largo del paquete debe ser un valor positivo")
                except:
                    print("Error, tipo de dato incorrecto.\n")

            if ((self.largo*self.alto*self.ancho)/5000) > 30:
                print("Error, el peso volumetrico del paquete supera los 30kg")
            else:
                break

        while True:
            try:
                self.valor_declarado = float(input("Digite el valor declarado del contenido del paquete: "))
                if self.valor_declarado > 0:
                    break
                else:
                    print("Error, el valor declarado debe ser un numero real positivo")
            except:
                print("Error, tipo de dato incorrecto.\n")

        if (self.valor_declarado < 2000000):
            while True:
                try:
                    usa_seguro = str(input("Desea asegurar el envio? (si,no): ")) # Por qué el str()?
                    if usa_seguro.lower() == "si":
                        self.usa_seguro = True
                    break
                except:
                    print("Error, tipo  de dato incorrecto. \n")

        #si el usuario ingresa un numero que no sea ni el uno ni el dos, el sistema le comunicara del error y le pedira
        #que ingrese los datos de nuevo

        while True:
            try:
                self.tipo_envio = int(input("Digite el tipo de envio: Estándar(1) o Express(2): "))
                if self.tipo_envio == self.TIPO_ESTANDAR or self.tipo_envio == self.TIPO_EXPRESS:
                    break
                else:
                    print("Error, el tipo de envio solo puede ser (1) o (2)\n")
            except:
                print("Error, tipo de dato incorrecto")

        if self.tipo_envio == self.TIPO_ESTANDAR:
            self.costo_envio = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_estandar,self.valor_declarado,self.usa_seguro)[0]
            self.costo_transporte = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_estandar,self.valor_declarado,self.usa_seguro)[2]
            self.valor_seguro = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_estandar,self.valor_declarado,self.usa_seguro)[3]
            self.fecha_estimada_entrega = self.fecha_creacion + dt.timedelta(days = self.zona.dias_habiles_estandar)
        else:
            self.costo_envio = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_express,self.valor_declarado,self.usa_seguro)[0]
            self.costo_transporte = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_express,self.valor_declarado,self.usa_seguro)[2]
            self.valor_seguro = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_express,self.valor_declarado,self.usa_seguro)[3]
            self.fecha_estimada_entrega = self.fecha_creacion + dt.timedelta(days = self.zona.dias_habiles_express)

        if self.valor_seguro > 0:
            self.usa_seguro = True

        self.estado = self.ESTADO_REGISTRADO


    def registrar_intentos_fallidos(self) -> None:

        """
            El método registrar_intentos_fallidos pide una observación al mensajero y crea un historial del envío asociado , y tiene un limite tres intentos, al tercero cambia el estado del envío a devuelto y genera el cargo por devolución

            Autor: Ashley

            Fecha de creación: 14/11/2026

        """

        print("\n## INFORMACIÓN DEL ENVÍO ##")
        print(f"\nEnvío a nombre de {self.cliente.nombre}")
        print(f"Id del envío {self.id_envio}")

        #Alex: Puse que dijera el estado en texto y no el número como tal
        # print(f"Estado actual del envío {self.estado}")

        if (self.estado == self.ESTADO_REGISTRADO):
            print("Estado actual del envío: Registrado")
        elif(self.estado == self.ESTADO_REBICIDO_BODEGA):
            print("Estado actual del envío: Recibido en bodega")
        elif(self.estado == self.ESTADO_TRANSITO):
            print("Estado actual del envío: En tránsito")
        elif(self.estado == self.ESTADO_REPARTO):
            print("Estado actual del envío: En reparto")
        elif(self.estado == self.ESTADO_ENTREGADO):
           print("Estado actual del envío: Entregado")        
        elif(self.estado == self.ESTADO_DEVUELTO):
            print("Estado actual del envío: Devuelto")        
        elif(self.estado == self.ESTADO_CANCELADO):
            print("Estado actual del envío: Cancelado")

        if self.num_intentos_fallidos <3:
            self.num_intentos_fallidos += 1
            while True:
                # try:
                #     observacion = input("\nIngrese la observación para la entrega fallida: ")
                #     break
                # except:
                #     print("Tipo de dato incorrecto")

                # Cambio hecho por Alex
                # Fecha: 17/11/2026
                observacion = input("\nIngrese la observación para la entrega fallida: ")
                if observacion.strip() != "":
                    break
                print("La observación no puede estar vacía. Intente nuevamente.")

            for i in range(len(self.historiales)):
                if self.historiales[i] == None:
                    hoy = date.today().strftime("%d/%m/%Y")
                    self.historiales[i] = Historial(hoy,observacion=observacion,entrega_fallida=True)
                    break


            # self.observaciones += f"\nObservación #{self.num_intentos_fallidos}" + " " + observacion

            print(f"\nLos datos se han actualizado, el número de intentos fallidos para el envío con ID {self.id_envio} es de {self.num_intentos_fallidos}")
            if self.num_intentos_fallidos == 3:
                self.estado = self.ESTADO_DEVUELTO
                self.mensajero.cant_envas -=1
                self.cargo_devolucion = (1/2)*(self.costo_transporte)
                self.costo_envio += self.cargo_devolucion
                self.fecha_envio_devuelto = hoy

        if self.num_intentos_fallidos == 3:
            print("El envío está registrado como devuelto")

        # print(f"\nTOTAL DE OBSERVACIONES\n {self.observaciones}")


    def cancelar_entrega(self) -> None:

        """
            El método cancelar_entrega cambia el estado de un envío a cancelado, teniendo en cuenta que solo puede estar previamente en estado registrado

            Autor: Ashley Zapata
            
            Fecha de creación:

        """

        if self.estado == self.ESTADO_REGISTRADO:
            print(f"\nDatos del envío a cancelar\n")
            print(f"ID del envío: {self.id_envio}\n")

            conf = input("¿Confirmar cancelación? (si/no): ")
            if conf.lower() == "si":
                self.estado = self.ESTADO_CANCELADO
                print("Envío cancelado con éxito")
            else:
                print("Volviendo al menú...")
                return

        elif self.estado == self.ESTADO_CANCELADO:
            print("El envío se encuentra actualmente cancelado")
            return

        else:
            print("El envío ya se encuentra en proceso, no es posible cancelarlo")
            return


    def actualizar_datos(self) -> None:

        """
            El método actualizar_datos le pide al operador de bodega por las medidas reales de las dimensiones del paquete, así como su peso
            (esto con las verificaciones de datos correspondientes). Si el peso real o el peso volumetrico resultan ser mayores a 30kg, el
            estado del paquete pasa a "Cancelado" de forma inmediata.
            De otra forma:
            Verifica que al menos uno de los datos suministrados sea diferente al dato original del paquete. Y si es el caso, le cambia los
            valores originales por los valores dados, además de recalcular los costos

            Autor: Ian Forero

            Fecha de creación: 8/11/2026

        """

        while True:
            try:
                peso_real = float(input("Digite el peso real del paquete: "))
                if peso_real > 0.0 and peso_real <= 30:
                    break
                elif peso_real <= 0.0:
                    print("Error, el peso del paquete debe ser un valor positivo")
                elif peso_real > 30:
                    print("Este paquete excede el limite de peso facturable y sera cancelado de forma inmediata.  ")
                    self.estado = self.ESTADO_CANCELADO
                    self.peso_paquete = peso_real
                    break
            except:
                print("Error, tipo de dato incorrecto.\n")

        while True and self.estado != self.ESTADO_CANCELADO:
            try:
                ancho_real = float(input("Digite el ancho real del paquete: "))
                if ancho_real > 0:
                    self.ancho = ancho_real
                    break
                else:
                    print("Error, el ancho del paquete debe ser un valor positivo")
            except:
                print("Error, tipo de dato incorrecto.\n")


        while True and self.estado != self.ESTADO_CANCELADO:
            try:
                alto_real = float(input("Digite el alto real del paquete: "))
                if alto_real > 0:
                    self.alto = alto_real
                    break
                else:
                    print("Error, el alto del paquete debe ser un valor positivo")
            except:
                print("Error, tipo de dato incorrecto.\n")


        while True and self.estado != self.ESTADO_CANCELADO:
            try:
                largo_real = float(input("Digite el largo real del paquete: "))
                if largo_real > 0:
                    self.largo =  largo_real
                    break
                else:
                    print("Error, el largo del paquete debe ser un valor positivo")
            except:
                print("Error, tipo de dato incorrecto.\n")

        if (self.estado != self.ESTADO_CANCELADO):
            if ((largo_real*ancho_real*alto_real)/5000) > 30:
                print("Este paquete excede el limite de peso facturable y sera cancelado de forma inmediata.  ")
                self.estado = self.ESTADO_CANCELADO

        if self.estado != self.ESTADO_CANCELADO:
            if largo_real != self.largo or alto_real != self.alto or ancho_real != self.ancho or peso_real != self.peso_paquete:
                self.largo =  largo_real
                self.alto = alto_real
                self.ancho = ancho_real
                self.peso_paquete = peso_real

                if self.tipo_envio == self.TIPO_ESTANDAR:
                    self.costo_envio = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_estandar,self.valor_declarado,self.usa_seguro)[0]
                    self.costo_transporte = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_estandar,self.valor_declarado,self.usa_seguro)[2]
                    self.valor_seguro = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_estandar,self.valor_declarado,self.usa_seguro)[3]
                else:
                    self.costo_envio = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_express,self.valor_declarado,self.usa_seguro)[0]
                    self.costo_transporte = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_express,self.valor_declarado,self.usa_seguro)[2]
                    self.valor_seguro = self.cotizar_envio(self.peso_paquete,self.alto,self.ancho,self.largo,self.zona.valor_por_kg_express,self.valor_declarado,self.usa_seguro)[3]
            if self.valor_seguro >0:
                self.usa_seguro = True

            print("Datos actualizados exitosamente")

        return None

    def registrar_entrega_exitosa(self) -> None:

        """
            El método registrar_entrega_exitosa verifica primero que el estado sea 4(en reparto). Luego, al esto significar que aún no han habido 3
            intentos fallidos, el programa busca un hueco vacío en la lista de historiales del envio. Al encontrarlo (que lo tiene que encontrar)
            usa datetime para extrar la fecha en la que se realizo la entrega, y pide por el nombre y documento de la persona que recibe.
            Finalmente, crea el historial y cambia su estado a 5(entregado)

            Autor: Ian Forero

            Fecha de creación: 9/11/2026

        """

        if self.estado == self.ESTADO_REPARTO:
            for i in range(len(self.historiales)):
                if self.historiales[i] == None:
                    hoy = date.today().strftime("%d/%m/%Y")
                    nombre_persona_recibe = input("Digite el nombre de la persona que recibe el paquete: ")
                    while True:
                        try:
                            documento_persona_recibe = int(input("Digite el documento de la persona que recibe el paquete: "))
                            if documento_persona_recibe > 0:
                                break
                            else:
                                ("Error, el documento solo puede ser un numero positivo")
                        except:
                            print("Error, el documento solo puede ser un numero positivo")
                    self.estado = self.ESTADO_ENTREGADO
                    self.historiales[i] = Historial(hoy,nombre_persona_recibe=nombre_persona_recibe,documento_persona_recibe=documento_persona_recibe)
                    self.fecha_entrega_realizada = dt.date.today()
                    # Alex: el atributo cantidad_entregas_exitosas solo se modifica en el método generar_reporte_mensajeros_mas_exitosos
                    # self.mensajero.cantidad_entregas_exitosas += 1
                    self.mensajero.cant_envas -=1
                    break

        return None



    def cotizar_envio(self, peso_real:float, alto:float, ancho:float, largo:float, valor_kg_zona:float = 0.0, valor_declarado:float = 0.0, seguro_activo:bool = False ) -> tuple[float,float,float,float]:

        """
            El método cotizar_envio toma como argumentos el peso del paquete, las dimensiones, el valor por kg de la zona, el valor declarado y si incluye seguro o no.
            Con base en el peso del paquete y las dimensiones de este, elige el mayor como peso facturable, y el costo de transporte lo calcula multiplicando el peso
            facturable por el valor por kg de la zona; luego si el valor declarado es mayor a 2 millones le asignado el seguro al 2% del valor declarado, sino dependiendo
            de la respuesta del cliente, se le asigna el seguro. Por el último el total corresponde a la suma del costo de transporte mas el costo de seguro

            PARAMS
                peso_real = Peso en kilogramos del envío
                alto = Alto del envío
                ancho = Ancho del envío
                largo = Largo del envío
                valor_kg_zona = Valor por kilogramo de la zona (teniendo en cuenta el tipo de envío)
                valor_declarado = Valor declarado del envío
                seguro_activo = Valor de verdad correspondiente a si tiene seguro o no

            RETURNS
                total = Valor total del envío
                peso_facturable = Valor del peso facturable del envío
                costo_transporte = Valor del transporte del envío
                costo_seguro = Valor del seguro del envío

            Autor: Alex Ramos
            Fecha de creación: 07/11/2026

        """
        total:float;
        peso_facturable:float;
        costo_transporte:float;
        costo_seguro:float = 0.0;
        peso_volumetrico:float;

        peso_volumetrico = (alto*ancho*largo)/5000

        if (peso_real >= peso_volumetrico):
            peso_facturable = math.ceil(peso_real)
        else:
            peso_facturable = math.ceil(peso_volumetrico)

        costo_transporte = peso_facturable*valor_kg_zona

        if(valor_declarado > 2000000):
            seguro_activo = True
            costo_seguro = valor_declarado*0.02

        else:
            if (seguro_activo):
                if(valor_declarado*0.02 >= 2000):
                    costo_seguro = valor_declarado*0.02
                else:
                    costo_seguro = 2000


        total = costo_transporte + costo_seguro

        return total, peso_facturable, costo_transporte, costo_seguro

    def mostrar_informacion_envio (self):

        """
            Este método muestra la información correspondiente a un envío

            Autor: Alex Ramos

            Fecha de creación: 19/11/2026
        """

        print(f"\nPeso del paquete: {self.peso_paquete}")

        if(self.tipo_envio == self.TIPO_ESTANDAR):
            print(f"Tipo de envío: estándar")
        elif (self.tipo_envio):
            print(f"Tipo de envío: express")

        print(f"Valor declarado: {self.valor_declarado}")
        print(f"Nombre del destinatario: {self.nombre_destinatario}")
        print(f"Dirección del destinatario: {self.direccion_destinatario}")
        print(f"Ciudad del destinatario: {self.ciudad_destinatario}")
        print(f"Teléfono del destinatario: {self.telefono_destinatario}")
        print(f"Documento del destinatario: {self.id_destinatario}")
        print(f"Alto del envío: {self.alto}")
        print(f"Ancho del envío: {self.ancho}")
        print(f"Largo del envío: {self.largo}")
        print(f"Id del envío: {self.id_envio}")
        print(f"Costo del envío: {self.costo_envio}")

        if (self.cargo_devolucion > 0):
            print(f"Cargo por devolución: {self.cargo_devolucion}")
        print(f"Fecha de creación: {self.fecha_creacion}")
        print(f"Fecha estimada de entrega: {self.fecha_estimada_entrega}")

        if (self.fecha_entrega_realizada != None):
            print(f"Fecha de entrega realizada: {self.fecha_entrega_realizada}")

        if (self.fecha_envio_devuelto != None):
            print(f"Fecha de envío devuelto: {self.fecha_envio_devuelto}")

        print(f"Cliente asociado: {self.cliente.nombre}")
        if (self.mensajero != None):
            print(f"Mensajero asociado: {self.mensajero.nombre}")

        print(f"Zona asociada: {self.zona.nombre}")

        if (self.estado == self.ESTADO_REGISTRADO):
            print("Estado: Registrado")
        elif(self.estado == self.ESTADO_REBICIDO_BODEGA):
            print("Estado: Recibido en bodega")
        elif(self.estado == self.ESTADO_TRANSITO):
            print("Estado: En tránsito")
        elif(self.estado == self.ESTADO_REPARTO):
            print("Estado: En reparto")
        elif(self.estado == self.ESTADO_ENTREGADO):
           print("Estado: Entregado")        
        elif(self.estado == self.ESTADO_DEVUELTO):
            print("Estado: Devuelto")        
        elif(self.estado == self.ESTADO_CANCELADO):
            print("Estado: Cancelado")

        if (self.num_intentos_fallidos > 0):
            print(f"Número de intentos fallidos: {self.num_intentos_fallidos}")




