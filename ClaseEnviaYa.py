import numpy as np
import datetime as dt
from ClaseHistorial import *
from ClaseZona import *
from ClaseUsuario import *
from ClaseEnvio import *
from conexion_supabase import supabase

class AppEnviaYa:

    """
    La clase AppEnviaYa representa la app que maneja la mayor parte de la lógica del sistema. 

    ATRIBUTOS:
    lista_usuarios: Arreglo de usuarios del sistema
    num_usuarios: Cantidad de usuarios registrados
    cantidad_mensajeros: Cantidad de usuarios de tipo mensajero
    usuario_actual: Número que identifica al usuario que está en la app
    lista_zonas: Arreglo de zonas del sistema
    num_zonas: Cantidad de zonas registradas
    lista_envios: Arreglo de envíos en el sistema
    num_envios: Cantidad de envíos en el sistema

    CONSTANTES:
    ARCHIVO_USUARIOS: Contiene la ruta del archivo en donde se guardan los usuarios
    ARCHIVO_ZONAS: Contiene la ruta del archivo en donde se guardan las zonas
    ARCHIVO_ENVIOS: Contiene la ruta del archivo en donde se guardan los envíos
    MAX_USUARIOS: Contiene el número máximo de usuarios que se pueden registrar en el sistema
    MAX_ZONAS: Contiene el número máximo de zonas que se pueden registrar en el sistema
    MAX_ENVIOS: Contiene el número máximo de envíos que se pueden registrar en el sistema

    Autor: Ian Forero
    Fecha de creación: 17/10/2026

    """

    # Atributos
    lista_usuarios : np.ndarray
    num_usuarios : int
    cantidad_mensajeros: int
    usuario_actual:int

    lista_zonas: np.ndarray
    num_zonas: int

    lista_envios: np.ndarray
    num_envios: int

    # CONSTANTES
    ARCHIVO_USUARIOS = "privado/datos_usuarios.npy"
    ARCHIVO_ZONAS = "privado/datos_zonas.npy"
    ARCHIVO_ENVIOS = "privado/datos_envios.npy"

    MAX_USUARIOS = 20
    MAX_ZONAS = 10
    MAX_ENVIOS = 20

    def __init__(self):

            # Carga los usuarios, zonas y envíos almacenados en sus archivos correspondientes
            # self.lista_usuarios, self.num_usuarios = self.cargar_datos(self.ARCHIVO_USUARIOS, self.MAX_USUARIOS)
            # self.lista_zonas, self.num_zonas = self.cargar_datos(self.ARCHIVO_ZONAS, self.MAX_ZONAS)
            # self.lista_envios, self.num_envios = self.cargar_datos(self.ARCHIVO_ENVIOS, self.MAX_ENVIOS)

        # Carga los usuarios, zonas y envíos desde Supabase
        self.lista_zonas, self.num_zonas = self.cargar_zonas()
        self.lista_usuarios, self.num_usuarios = self.cargar_usuarios()
        self.lista_envios, self.num_envios = self.cargar_envios()

            # self.lista_envios = np.full((20),fill_value= None, dtype=Envio)
            # self.lista_usuarios = np.full((20),fill_value= None, dtype=Usuario)
            # self.lista_zonas = np.full((10),fill_value= None, dtype=Zona)
        self.usuario_actual = -1
        
        # Bucle para tener la cantidad actual de mensajeros almacenada
        self.cantidad_mensajeros = 0
        for i in range (len(self.lista_usuarios)):
            if (self.lista_usuarios[i] != None):
                if (self.lista_usuarios[i].tipo_usuario == Usuario.PERFIL_MENSAJERO):
                    self.cantidad_mensajeros += 1
        
        # Si no hay usaurios se crea un ADMIN por defecto
        if (self.num_usuarios == 0):
            self.lista_usuarios[0] = Usuario(nombre="Heracio", id_usuario=111, tipo_usuario = Usuario.PERFIL_ADMINISTRADOR,correo = "taintedlost@gmail.com", telefono = 3135884380, direccion = "Envigado", contrasenna="carlos")
            self.num_usuarios = 1

            if (self.guardar_datos(self.lista_usuarios, self.ARCHIVO_USUARIOS)):
                    print("Se ha guardado con éxito un primer administrador.")
            else:
                print("Ha habido un error al guardar al primer administrador.")

        # Si no hay zonas se crea una Zona por defecto
        if (self.num_zonas == 0):
            self.lista_zonas[0] = Zona()
            self.lista_zonas[0].nombre = "Lorica"
            self.lista_zonas[0].descripcion = "Costeños"
            self.lista_zonas[0].valor_por_kg_estandar = 2000
            self.lista_zonas[0].dias_habiles_estandar = 4
            self.lista_zonas[0].valor_por_kg_express = 4000
            self.lista_zonas[0].dias_habiles_express = 2
            self.num_zonas = 1

            if (self.guardar_datos(self.lista_zonas, self.ARCHIVO_ZONAS)):
                    print("Se ha guardado con éxito una primera zona.")
            else:
                print("Ha habido un error al guardar la primera zona.")


    # def cargar_datos(self, archivo: str, num_max_datos: int) -> tuple[np.ndarray, int]:
    #     """ 
    #           Este método fue reemplazado por cargar_zonas,cargar_usuarios,cargar_envios porque paso de trabajarse con archivos tipo npy a    supabase

    #          Este método carga los datos de un archivo, en un arreglo específico

    #         PARAMS
    #             archivo = URL relativa del archivo a abrir
    #             num_max_datos = indica el tamaño máximo de datos que almacena el arreglo

    #         RETURNS
    #             arreglo_de_datos = arreglo con los datos cargados
    #             num_datos = cantidad de datos cargados en el arreglo
    #     """
    #     try:
    #         arreglo_de_datos = np.load(archivo, allow_pickle=True)
    #         i = 0
    #         while (arreglo_de_datos[i] != None):
    #             i += 1
    #         return arreglo_de_datos, i
    #     except (FileNotFoundError, EOFError):
    #         print (f"No se pudo cargar el archivo {archivo}. Se creó un arreglo de datos vacío!")
    #         arreglo_de_datos = np.full((num_max_datos), fill_value=None, dtype=object)
    #         return arreglo_de_datos, 0

    def cargar_zonas(self) -> tuple[np.ndarray, int]:
        """ Este método carga los datos correspondientes a las zonas del sistema

            RETURNS
                arreglo = arreglo de las zonas con sus datos
                min(len(filas), self.MAX_ZONAS) = cantidad de datos cargados en el arreglo
        """
        
        arreglo = np.full((self.MAX_ZONAS), fill_value=None, dtype=object)
        respuesta = supabase.table("zonas").select("*").execute()
        filas = respuesta.data or []

        for i, f in enumerate(filas):
            if i >= self.MAX_ZONAS:
                break
            z = Zona()
            z.nombre = f["nombre"]
            z.descripcion = f["descripcion"]
            z.activa = bool(f["activa"])
            z.valor_por_kg_estandar = float(f["valor_por_kg_estandar"])
            z.dias_habiles_estandar = int(f["dias_habiles_estandar"])
            z.valor_por_kg_express = float(f["valor_por_kg_express"])
            z.dias_habiles_express = int(f["dias_habiles_express"])
            arreglo[i] = z

        return arreglo, min(len(filas), self.MAX_ZONAS)
    

    def cargar_usuarios(self) -> tuple[np.ndarray, int]:
        """ Este método carga los datos correspondientes a las zonas del sistema

            RETURNS
                arreglo = arreglo de los usuarios con sus datos
                min(len(filas), self.MAX_USUARIOS) = cantidad de datos cargados en el arreglo
        """

        arreglo = np.full((self.MAX_USUARIOS), fill_value=None, dtype=object)
        respuesta = supabase.table("usuarios").select("*").execute()
        filas = respuesta.data or []

        for i, f in enumerate(filas):
            if i >= self.MAX_USUARIOS:
                break
            u = Usuario(
                nombre=f["nombre"],
                id_usuario=int(f["id_usuario"]),
                tipo_usuario=int(f["tipo_usuario"]),
                correo=f["correo"],
                telefono=int(f["telefono"]),
                direccion=f["direccion"],
                contrasenna=f["contrasenna"],
                placa_vehiculo=f.get("placa_vehiculo") or "",
                zona_atiende=f.get("zona_atiende") or "",
                cant_envas = int(f.get("cant_envas") or 0),
                cantidad_entregas_exitosas = int(f.get("cantidad_entregas_exitosas") or 0)
            )
            arreglo[i] = u

        return arreglo, min(len(filas), self.MAX_USUARIOS)

    def _convertir_fecha(self, valor) -> dt.date:
        """ Convierte una fecha que viene de Supabase como texto en un objeto de fecha con el formato correcto

            PARAMS
                valor = valor a convertir en formato fecha
            RETURNS
                dt.date.fromisoformat(str(valor)[:10]) = la fecha en el formato adecaudo
        """
        if not valor:
            return None
        texto = str(valor)[:10]
        for formato in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                return dt.datetime.strptime(texto, formato).date()
            except ValueError:
                continue
        return None

    def _buscar_usuario(self, id_usuario):
        """ Busca un determinado usuario por su id, ya sea el cliente o el mensajero asociado

            PARAMS
                id_usuario = id del usuario a buscar
            RETURNS
                u = usuario asociado con el id que coincide
        """

        if id_usuario is None:
            return None
        for u in self.lista_usuarios:
            if u is not None and u.id_usuario == int(id_usuario):
                return u
        return None

    def _buscar_zona(self, nombre_zona):
        """ Busca una zona por su nombre

            PARAMS
                nombre_zona = nombre de la zona a buscar
            RETURNS
               z = zona con el nombre que coincide
        """

        if not nombre_zona:
            return None
        for z in self.lista_zonas:
            if z is not None and z.nombre == nombre_zona:
                return z
        return None

    def cargar_envios(self) -> tuple[np.ndarray, int]:
        """ Este método carga los datos correspondientes a las zonas del sistema

            RETURNS
                arreglo = arreglo de los usuarios con sus datos
                min(len(filas), self.MAX_USUARIOS) = cantidad de datos cargados en el arreglo
        """
                
        arreglo = np.full((self.MAX_ENVIOS), fill_value=None, dtype=object)
        respuesta = supabase.table("envios").select("*").execute()
        filas = respuesta.data or []

        for i, f in enumerate(filas):
            if i >= self.MAX_ENVIOS:
                break
            e = Envio()
            e.id_envio = int(f["id_envio"])
            e.peso_paquete = float(f["peso_paquete"])
            e.tipo_envio = int(f["tipo_envio"])
            e.valor_declarado = float(f["valor_declarado"])
            e.nombre_destinatario = f["nombre_destinatario"]
            e.direccion_destinatario = f["direccion_destinatario"]
            e.ciudad_destinatario = f["ciudad_destinatario"]
            e.telefono_destinatario = int(f["telefono_destinatario"])
            e.id_destinatario = int(f.get("id_destinatario") or 0)
            e.alto = float(f["alto"])
            e.ancho = float(f["ancho"])
            e.largo = float(f["largo"])
            e.costo_envio = float(f["costo_envio"])
            e.usa_seguro = bool(f["usa_seguro"])
            e.costo_transporte = float(f["costo_transporte"])
            e.valor_seguro = float(f["valor_seguro"])
            e.cargo_devolucion = float(f["cargo_devolucion"])
            e.fecha_creacion = self._convertir_fecha(f.get("fecha_creacion"))
            e.fecha_estimada_entrega = self._convertir_fecha(f.get("fecha_estimada_entrega"))
            e.fecha_entrega_realizada = self._convertir_fecha(f.get("fecha_entrega_realizada"))
            e.fecha_envio_devuelto = self._convertir_fecha(f.get("fecha_envio_devuelto"))
            e.estado = int(f["estado"])
            e.num_intentos_fallidos = int(f["num_intentos_fallidos"])

            # Volvemos a enlazar objetos cliente, mensajero y zona usando las funciones para buscar cada uno por su id o nombre
            e.cliente = self._buscar_usuario(f.get("cliente_id"))
            e.mensajero = self._buscar_usuario(f.get("mensajero_id"))
            e.zona = self._buscar_zona(f.get("zona_nombre"))

            # Reconstruimos los historiales
            historiales_json = f.get("historiales") or []
            e.historiales = []
            for h_dict in historiales_json:
                h = Historial()
                h.fecha = self._convertir_fecha(h_dict.get("fecha"))
                h.observacion = h_dict.get("observacion") or ""
                h.nombre_persona_recibe = h_dict.get("nombre_persona_recibe") or ""
                h.documento_persona_recibe = int(h_dict.get("documento_persona_recibe") or 0)
                h.entrega_fallida = bool(h_dict.get("entrega_fallida"))
                e.historiales.append(h)

            arreglo[i] = e

        return arreglo, min(len(filas), self.MAX_ENVIOS)


    def guardar_datos(self, arreglo_de_datos: np.ndarray, archivo: str) -> bool:
        """ Guarda los datos del arreglo en la tabla correspondiente de Supabase.

            PARAMS
                arreglo_de_datos = arreglo Numpy con los datos a alamcenar
                archivo = URL relativa del archivo en el que se almacenarán los datos

            RETURNS
                True si almacena los datos correctamente en el archivo
                False si no logra almacenar los datos en el archivo
        """
        try:
            datos_subir = []

            if archivo == self.ARCHIVO_ZONAS:
                tabla = "zonas"
                for z in arreglo_de_datos:
                    if z is not None:
                        datos_subir.append({
                            "nombre": z.nombre,
                            "descripcion": z.descripcion,
                            "activa": bool(z.activa),
                            "valor_por_kg_estandar": float(z.valor_por_kg_estandar),
                            "dias_habiles_estandar": int(z.dias_habiles_estandar),
                            "valor_por_kg_express": float(z.valor_por_kg_express),
                            "dias_habiles_express": int(z.dias_habiles_express),
                        })

            elif archivo == self.ARCHIVO_USUARIOS:
                tabla = "usuarios"
                for u in arreglo_de_datos:
                    if u is not None:
                        datos_subir.append({
                            "id_usuario": int(u.id_usuario),
                            "nombre": u.nombre,
                            "tipo_usuario": int(u.tipo_usuario),
                            "correo": u.correo,
                            "telefono": int(u.telefono),
                            "direccion": u.direccion,
                            "contrasenna": u.contrasenna,
                            "placa_vehiculo": u.placa_vehiculo or "",
                            "zona_atiende": u.zona_atiende or "",
                            "cant_envas": int(getattr(u, "cant_envas", 0)),
                            "cantidad_entregas_exitosas": int(getattr(u, "cantidad_entregas_exitosas", 0)),
                        })

            elif archivo == self.ARCHIVO_ENVIOS:
                tabla = "envios"
                for e in arreglo_de_datos:
                    if e is not None:
                        historiales_list = []
                        for h in e.historiales:
                            if h is not None:
                                historiales_list.append({
                                    "fecha": str(h.fecha) if h.fecha else None,
                                    "observacion": h.observacion or "",
                                    "nombre_persona_recibe": h.nombre_persona_recibe or "",
                                    "documento_persona_recibe": int(h.documento_persona_recibe or 0),
                                    "entrega_fallida": bool(h.entrega_fallida),
                                })

                        datos_subir.append({
                            "id_envio": int(e.id_envio),
                            "peso_paquete": float(e.peso_paquete),
                            "tipo_envio": int(e.tipo_envio),
                            "valor_declarado": float(e.valor_declarado),
                            "nombre_destinatario": e.nombre_destinatario,
                            "direccion_destinatario": e.direccion_destinatario,
                            "ciudad_destinatario": e.ciudad_destinatario,
                            "telefono_destinatario": int(e.telefono_destinatario),
                            "id_destinatario": int(getattr(e, "id_destinatario", 0)),
                            "alto": float(e.alto),
                            "ancho": float(e.ancho),
                            "largo": float(e.largo),
                            "historiales": historiales_list,
                            "costo_envio": float(e.costo_envio),
                            "usa_seguro": bool(e.usa_seguro),
                            "costo_transporte": float(e.costo_transporte),
                            "valor_seguro": float(e.valor_seguro),
                            "cargo_devolucion": float(e.cargo_devolucion),
                            "fecha_creacion": str(e.fecha_creacion) if e.fecha_creacion else None,
                            "fecha_estimada_entrega": str(e.fecha_estimada_entrega) if e.fecha_estimada_entrega else None,
                            "fecha_entrega_realizada": str(e.fecha_entrega_realizada) if e.fecha_entrega_realizada else None,
                            "fecha_envio_devuelto": str(e.fecha_envio_devuelto) if e.fecha_envio_devuelto else None,
                            "cliente_id": int(e.cliente.id_usuario) if e.cliente else None,
                            "mensajero_id": int(e.mensajero.id_usuario) if e.mensajero else None,
                            "estado": int(e.estado),
                            "num_intentos_fallidos": int(e.num_intentos_fallidos),
                            "zona_nombre": e.zona.nombre if e.zona else None,
                        })
            else:
                return False

            if datos_subir:
                supabase.table(tabla).upsert(datos_subir).execute()
            return True

        except Exception as err:
            print(f"Error al guardar en Supabase ({archivo}): {err}")
            return False
        

    def registrar_usuario(self)-> Usuario:

        """
            El método registrar_usuario pregunta por los datos de usuario. Luego, usa un bucle for para recorrer el
            arreglo de usuarios de la app, y en caso de que encuentre una casilla vacía la llena con el objeto usuario de dichos datos.
            Asimismo, guarda en "usuario actual" el indice del arreglo en el que quedó guardado, por si se tiene que usar luego

            Autor: Ian Forero

            Fecha de creación: 17/10/2026
        """

        if self.usuario_actual != -1:

            Error = True
            cont=1
            print("\n## REGISTRO DE USUARIO ##\n")
            nombre = input("\nDigite el nombre de usuario: ")
            while (cont != 0):
                cont=0
                while True:
                    try:
                        id_usuario = int(input("Digite la id del usuario: "))
                        break
                    except:
                        print("Error, tipo de dato incorrecto. \n")
                for i in range(len(self.lista_usuarios)):
                    if self.lista_usuarios[i] != None:
                        if self.lista_usuarios[i].id_usuario == id_usuario:
                            print("Error: El documento seleccionado ya fue registrado para otra cuenta.\n")
                            cont +=1
                            break

            while Error:
                Error = True
                while True:
                    try:
                        tipo_usuario = int(input(f"Digite el tipo de usuario ({Usuario.PERFIL_CLIENTE}.Cliente, {Usuario.PERFIL_MENSAJERO}.Mensajero, {Usuario.PERFIL_OPERADOR}.Operador de bodega, {Usuario.PERFIL_ADMINISTRADOR}.Administrador): "))
                        break
                    except:
                        print("Error, tipo de dato incorrecto. \n")
                if tipo_usuario < Usuario.PERFIL_CLIENTE or tipo_usuario > Usuario.PERFIL_ADMINISTRADOR:
                    print("Error, el numero dado no es uno de los posibles. \n")
                else:
                    Error = False
            correo = input("digite su correo electronico: ")
            while True:
                try:
                    telefono = int(input("digite su numero de telefono: "))
                    break
                except:
                    print("Error, tipo de dato incorrecto. \n")
            direccion = input("digite su direccion: ")
            contrasenna = input("digite su contraseña: ")

            placa_vehiculo = ""
            zona_atiende = ""

            if tipo_usuario == Usuario.PERFIL_MENSAJERO:
                placa_vehiculo = input("Digite la placa del vehiculo que maneja el mensajero: ")
                not_found = True
                while not_found:
                    zona_atiende = input("Digite la zona en la cual el mensajero va a atender: ")
                    for i in range(len(self.lista_zonas)):
                        if self.lista_zonas[i] != None:
                            if self.lista_zonas[i].nombre.lower() == zona_atiende.lower():
                                not_found = False
                    if not_found:
                        print("No se ha encontrado una zona con ese nombre. \n")

            for i in range (len(self.lista_usuarios)):
                if self.lista_usuarios[i] == None:
                    self.lista_usuarios[i] = Usuario(nombre,id_usuario,tipo_usuario,correo,telefono,direccion,contrasenna,placa_vehiculo,zona_atiende)
                    print("\nEl usuario ha sido creado con exito \n")
                    break

        else:
            cont=1
            print("\n## REGISTRO DE USUARIO ##\n")
            nombre = input("\nDigite su nombre de usuario: ")
            while (cont != 0):
                cont=0
                while True:
                    try:
                        id_usuario = int(input("Digite su id de usuario: "))
                        break
                    except:
                        print("Error, tipo de dato incorrecto. \n")
                for i in range(len(self.lista_usuarios)):
                    if self.lista_usuarios[i] != None:
                        if self.lista_usuarios[i].id_usuario == id_usuario:
                            print("Error: El documento seleccionado ya fue registrado para otra cuenta.\n")
                            cont +=1
                            break

            tipo_usuario = Usuario.PERFIL_CLIENTE
            correo = input("Digite su correo electronico: ")
            while True:
                try:
                    telefono = int(input("Digite su numero de telefono: "))
                    break
                except:
                    print("Error, tipo de dato incorrecto. \n")
            direccion = input("Digite su direccion: ")
            contrasenna = input("Digite su contraseña: ")

            for i in range (len(self.lista_usuarios)):
                if self.lista_usuarios[i] == None:
                    self.lista_usuarios[i] = Usuario(nombre,id_usuario,tipo_usuario,correo,telefono,direccion,contrasenna)
                    self.usuario_actual = i
                    print("\nUsted ha ingresado con éxito \n")

                    break
    #Ash: método prueba actualizar datos usuario

    def actualizar_datos_usuario(self):

        """
            Este método actualiza la información correspondiente a un usuario verificando que el Id proporcionado concuerde con usuario del arreglo de usuarios
        
            PARAMS
                lista_zonas = Arreglo de zonas del sistema
                        
            Autor: Ashley Zapata
                    
            Fecha de creación: 22/11/2026
        """
        
        cont: int = 0
        print("\nActualizar datos usuario")
        print("\nLista de usuarios\n")
        for i in range(len(self.lista_usuarios)):
            if self.lista_usuarios[i] != None:
                self.lista_usuarios[i].mostrar_informacion_usuario()
                cont += 1
        if cont > 0:
            nohay = True
            sigue = True

            while (nohay and sigue):
                while True:
                    try:
                        id_cambio = int(input("Ingrese el ID del usuario para modificar: "))
                        if id_cambio >= 0:
                            break
                        else:
                            print("Debe ser un número mayor o igual a 0")
                    except:
                        print("Tipo de dato incorrecto")

                for i in range(len(self.lista_usuarios)):
                    if self.lista_usuarios[i] != None:
                        if self.lista_usuarios[i].id_usuario == id_cambio:
                            self.lista_usuarios[i].actualizar_usuario(self.lista_zonas)
                            nohay = False

                            if (not self.guardar_datos(self.lista_usuarios, self.ARCHIVO_USUARIOS)):
                                print("No se pudo guardar el archivo de usuarios")
                            else:
                                print("\nDatos del usuario actualizados con éxito.\n")
                            break

                if (nohay):
                    print("No se encontró usuario con el ID ingresado")
                    cont = input("¿Volver a intentar? si/no: ")
                    if cont.lower() == "no":
                        sigue = False
        else:
            print("No se encontraron usuarios")
            

    def iniciar_sesion(self)->None:

        """
            El método iniciar_sesion pregunta por la id y contraseña del usuario. Luego, usa un bucle para recorrer la lista de usuarios y busca uno
            que tenga el usuario y contraseña suministrados. En caso de no encontrarlos, se le comunica al usuario y se le pregunta si quiere intentarlo de nuevo o no.

            Autor: Ian Forero

            Fecha de creación: 18/10/2026

        """

        sin_iniciar_sesion = True
        continuar = "si"

        print("\n## INICIO DE SESIÓN ##\n")
        while sin_iniciar_sesion and continuar.lower() == "si":
            while True:
                try:
                    id = int(input("Digite la id de su cuenta: "))
                    break
                except:
                    print("Error, tipo de dato incorrecto. \n")
            contrasenna:str = input("Digite la contraseña de su cuenta: ")
            for i in range(len(self.lista_usuarios)):
                if self.lista_usuarios[i]!=None:
                    if self.lista_usuarios[i].id_usuario == id and self.lista_usuarios[i].contrasenna == contrasenna:
                        print(f"Datos autenticados. Usted ha inciado sesión correctamente")
                        self.usuario_actual = i
                        sin_iniciar_sesion = False
                        break
            if sin_iniciar_sesion:
                continuar = input("Usuario o contraseña incorrectos. Desea intentar otra vez? (si/no): ")


    def consultar_zona(self) -> None:
        """
            El método consultar_zona usa un bucle for para buscar en el arreglo de zonas por zonas no vacias. En caso de encontrarlas (cont > 0),
            imprime los datos de cada una de ellas. de lo contrario (cont == 0), imprime que aun no hay zonas registradas

            Autor: Ian Forero

            Fecha de creación: 17/10/2026

        """

        cont:int = 0
        print("\n## INFORMACIÓN DE LAS ZONAS ##")
        for i in range(len(self.lista_zonas)):
            if self.lista_zonas[i] != None:
                cont += 1
                print(f"\nzona {cont}:\n ")
                print(f"Nombre de la zona: {self.lista_zonas[i].nombre}")
                print(f"Descripcion: {self.lista_zonas[i].descripcion}")
                if self.lista_zonas[i].activa:
                    print("Activa: si")
                else:
                    print("Activa: no")

                print(f"Valor por kilogramo estándar: ${self.lista_zonas[i].valor_por_kg_estandar}")
                print(f"Días habiles de la entrega estándar: {self.lista_zonas[i].dias_habiles_estandar}")
                print(f"Valor por kilogramo express: ${self.lista_zonas[i].valor_por_kg_express}")
                print(f"Días habiles de la entrega express: {self.lista_zonas[i].dias_habiles_express}\n")


        if cont == 0:
            print("Aún no hay zonas\n")

    #Este caso (historial de envios) usa un bucle for para recorrer el arreglo de envios.para cada dato guardado en el indice
    #i de la lista, SI NO ESTA VACIO (tiene un envio dentro), entonces compara la id del usuario que hizo el envio con la id
    #del usuario actual. finalmente, si los datos coinciden,el caso muestra los datos del envio asociado

    #si no encuentra ninguno (cont == 0), comunica al usuario que no tiene envios asociados a el

    def revisar_historial_envios(self) -> int:

        """
        El método revisar_historial_envios usa un bucle for para recorrer el arreglo de envíos. Para cada dato guardado en el indice
        i de la lista, SI NO ESTá VACIO (tiene un envio dentro), entonces compara la id del usuario que hizo el envio con la id
        del usuario actual. Finalmente, si los datos coinciden, el caso muestra los datos del envio asociado si no encuentra ninguno (cont == 0),
        comunica al usuario que no tiene envios asociados a él

        RETURNS
            cont = Número de envíos


        Autor: Ian Forero
        Fecha de creación: 17/10/2026

        """

        cont = 0

        print("\n## HISTORIAL DE ENVÍOS ##\n")

        for i in range(len(self.lista_envios)):
            if self.lista_envios[i] != None:
                if self.lista_envios[i].cliente.id_usuario == self.lista_usuarios[self.usuario_actual].id_usuario:
                    cont += 1

                    print(f"\nEnvio {cont}: \n")
                    print(f"Nombre del cliente asociado: {self.lista_envios[i].cliente.nombre}")
                    print(f"Nombre del destinatario: {self.lista_envios[i].nombre_destinatario}")
                    print(f"Peso del paquete: {self.lista_envios[i].peso_paquete}")
                    print(f"Alto del paquete: {self.lista_envios[i].alto}")
                    print(f"Ancho del paquete: {self.lista_envios[i].ancho}")
                    print(f"Largo del paquete: {self.lista_envios[i].largo}")
                    print(f"Valor declarado: {self.lista_envios[i].valor_declarado}")
                    if self.lista_envios[i].tipo_envio == Envio.TIPO_ESTANDAR:
                        print("Tipo de envio: estandar")
                    else:
                        print("Tipo de envio: express")

                    txt = "Estado: "
                    print(f"Zona asociada: {self.lista_envios[i].zona.nombre}")
                    match self.lista_envios[i].estado:
                        case Envio.ESTADO_REGISTRADO:
                            txt += "Registrado"
                        case Envio.ESTADO_REBICIDO_BODEGA:
                            txt += "Recibido en bodega"
                        case Envio.ESTADO_TRANSITO:
                            txt += "En transito"
                        case Envio.ESTADO_REPARTO:
                            txt += "En reparto"
                        case Envio.ESTADO_ENTREGADO:
                            txt += "Entregado"
                        case Envio.ESTADO_DEVUELTO:
                            txt += "Devuelta"
                        case Envio.ESTADO_CANCELADO:
                            txt += "Cancelada"
                            if (self.lista_envios[i].peso_paquete > 30):
                                txt += f". Motivo: peso del paquete equivalente a {self.lista_envios[i].peso_paquete}kg excedió el limite de 30 kg"
                            elif ((self.lista_envios[i].alto*self.lista_envios[i].ancho*self.lista_envios[i].largo)/5000 > 30):
                                txt += f". Motivo: peso volumetrico del paquete equivalente a {(self.lista_envios[i].alto*self.lista_envios[i].ancho*self.lista_envios[i].largo)/5000}kg excedió el límite de 30 kg"
                    print(txt)

                    if self.lista_envios[i].estado != Envio.ESTADO_CANCELADO:
                        if self.lista_envios[i].estado >= Envio.ESTADO_TRANSITO:
                            print(f"Mensajero asignado: {self.lista_envios[i].mensajero.nombre}")
                        print(f"Costo del envio: {self.lista_envios[i].costo_envio}")
                        print(f"Costo del transporte: {self.lista_envios[i].costo_transporte}")
                        if self.lista_envios[i].estado == Envio.ESTADO_DEVUELTO:
                            print(f"Cargo adicional por devolucion: {self.lista_envios[i].cargo_devolucion}")

                        if self.lista_envios[i].usa_seguro:
                            print("El envio dispone de seguro")
                            print(f"El valor del seguro es de: {self.lista_envios[i].valor_seguro}")
                        else:
                            print("El envio no dispone de seguro")
                    print(f"Id del envio: {self.lista_envios[i].id_envio}")
                    print(f"Intentos de entrega fallidos del envío: {self.lista_envios[i].num_intentos_fallidos}")
                    print(f"Fecha de creación: {self.lista_envios[i].fecha_creacion}")
                    if self.lista_envios[i].estado != Envio.ESTADO_ENTREGADO and self.lista_envios[i].estado != Envio.ESTADO_CANCELADO:
                        print(f"Fecha estimada de entrega: {self.lista_envios[i].fecha_estimada_entrega}")
                    if (self.lista_envios[i].estado == Envio.ESTADO_ENTREGADO):
                        print(f"Fecha de entrega realizada: {self.lista_envios[i].fecha_entrega_realizada}\n")

        if cont == 0:
            print("\nAún no tiene envíos asociados\n")
        return cont


    def despachar_envio(self) -> None:

        """
            El método despachar_envio ...

            Autor: Ashley Zapata

            Fecha de creación:

        """

        bodega: int = 0
        print("\nLISTA DE ENVÍOS EN BODEGA")
        for i in range(len(self.lista_envios)):
            if self.lista_envios[i] != None:
              if self.lista_envios[i].estado == Envio.ESTADO_REBICIDO_BODEGA:
                bodega += 1
                print(f"\n#{bodega}")
                print(f"Cliente: {self.lista_envios[i].cliente.nombre}")
                print(f"ID del envío: {self.lista_envios[i].id_envio}")
                print(f"Zona envío: {self.lista_envios[i].zona.nombre}")
                if(self.lista_envios[i].tipo_envio == Envio.TIPO_ESTANDAR):
                    print("Tipo del envío: estándar")
                else:
                    print("Tipo del envío: express")

        if bodega == 0:
            print("No hay ningún envío en bodega")
            #acaba
            return

        while True:
            try:
                id_desp = int(input("Ingrese el ID del envío al que desea asignarle mensajero: "))
                if id_desp >= 0 :
                    break
                else:
                    print("ID debe ser un número mayor o igual a 0")
            except:
                print("Tipo de dato incorrecto")

        guardar_envio :int = -1
        for i in range(len(self.lista_envios)):
            if self.lista_envios[i] != None:
                if self.lista_envios[i].id_envio == id_desp and self.lista_envios[i].estado == Envio.ESTADO_REBICIDO_BODEGA:
                    guardar_envio = i
                    break
        if guardar_envio == -1:
            print("El ID ingresado no coincide con ningún envío")
            return
        mensajeros : int = 0
        print("\nLISTA DE MENSAJEROS DISPONIBLES")
        for i in range(len(self.lista_usuarios)):
            if self.lista_usuarios[i] != None:
                if self.lista_usuarios[i].tipo_usuario == Usuario.PERFIL_MENSAJERO:
                    if self.lista_usuarios[i].cant_envas <= 15 and self.lista_usuarios[i].zona_atiende.lower() == self.lista_envios[guardar_envio].zona.nombre.lower():
                        mensajeros += 1
                        print(f"\n#{mensajeros}")
                        print(f"Nombre mensajero: {self.lista_usuarios[i].nombre}")
                        print(f"ID del mensajero: {self.lista_usuarios[i].id_usuario}")
                        print(f"Placa del vehículo: {self.lista_usuarios[i].placa_vehiculo}")
                        print(f"Zonas que atiende: {self.lista_usuarios[i].zona_atiende}")
                        print(f"Envíos pendientes: {self.lista_usuarios[i].cant_envas}")
        if mensajeros == 0:
            print("No hay mensajeros disponibles")
            return

        while True:
            try:
                asignado = int(input("Ingrese la ID del mensajero que desea asignar: "))
                if asignado >= 0:
                    break
                else:
                    print("Debe ser número mayor o igual a 0")
            except:
                print("Tipo de dato incorecto")

        guardar_mensajero : int = -1
        for i in range(len(self.lista_usuarios)):
            if self.lista_usuarios[i] != None and self.lista_usuarios[i].tipo_usuario == Usuario.PERFIL_MENSAJERO:
                if self.lista_usuarios[i].id_usuario == asignado and self.lista_usuarios[i].cant_envas <=15 and self.lista_usuarios[i].zona_atiende.lower() == self.lista_envios[guardar_envio].zona.nombre.lower():
                    guardar_mensajero = i
                    break

        if guardar_mensajero == -1:
            print("El mensajero seleccionado no cumple los requisitos")
            return

        mensajero_asignado = self.lista_usuarios[guardar_mensajero]
        envio_asignado = self.lista_envios[guardar_envio]

        envio_asignado.mensajero = mensajero_asignado
        envio_asignado.estado = Envio.ESTADO_TRANSITO
        mensajero_asignado.cant_envas += 1

        print(f"Envío despachado con éxito, el envío con id {envio_asignado.id_envio} fue asignado al mensajero {mensajero_asignado.nombre} con ID {mensajero_asignado.id_usuario}")


    def consultar_seguimiento_envio(self) -> None:

        """
            El método consultar_seguimiento_envio despliega el historial de envios al usuario. Luego, le pide al cliente la id del envio cuyo seguimiento
            desea consultar. Si encuentra un envio perteneciente al usuario actual con la id suministrada, entonces busca el arreglo de Historiales
            de ese envio. Si el arreglo de Historiales esta vacio (como pasaria para envios cuyo estado sea menor a 4(en reparto) ), se le comunica al
            cliente que ese envio todavia no tiene seguimientos. De lo contrario, muestra al usuario cada historial de la siguiente forma:

            si el historial  especifico es resultado de un intento fallido, el formato lo presenta como fecha y observacion
            si el historial especifico es el resultado de un intento exitoso, el formato lo presenta como fecha, nombre y documento de quien recibe

            Finalmente, si no se encuentra un envio perteneciente al usuario con la id suministrada, entonces se le comunica al usuario que todavia no
            tiene envios asociados

            Autor: Ian Forero

            Fecha de creación: 9/11/2026

        """

        cont = self.revisar_historial_envios()
        if cont > 0:
            not_found = True
            while not_found:
                no_historial = True
                while True:
                    try:
                        id_envio_consulta = int(input("\nDigite la id del envio cuyo seguimiento desea consultar: "))
                        if id_envio_consulta >= 0:
                            break
                        else:
                            print("Error, la id del envio solo puede ser positiva o 0")
                    except:
                        print("Error, tipo de dato incorrecto. ")

                for i in range(len(self.lista_envios)):
                    if self.lista_envios[i] != None:
                        if ( self.lista_envios[i].cliente.id_usuario == self.lista_usuarios[self.usuario_actual].id_usuario ) and ( self.lista_envios[i].id_envio == id_envio_consulta):
                            not_found = False
                            print("\n## SEGUIMIENTO DEL ENVIO ##\n")
                            for j in range (len(self.lista_envios[i].historiales)):
                                if self.lista_envios[i].historiales[j] != None:
                                    no_historial = False
                                    print(f"Intento {j+1}\n")
                                    print(f"Fecha: {self.lista_envios[i].historiales[j].fecha}")
                                    if self.lista_envios[i].historiales[j].entrega_fallida:
                                        print("Entrega: Fallida")
                                        print(f"Observacion: {self.lista_envios[i].historiales[j].observacion}\n")
                                    else:
                                        print("Entrega: Exitosa")
                                        print(f"Persona que recibe: {self.lista_envios[i].historiales[j].nombre_persona_recibe}")
                                        print(f"Documento persona que recibe: {self.lista_envios[i].historiales[j].documento_persona_recibe}\n")

                if not_found:
                    print("No se encontraron envios con la id suministrada")
                else:
                    if no_historial:
                        print("No se encontraron seguimientos para el envio con la id suministrada ")
        else:
            print("Aun no tiene envios asociados. ")

        return None


    def consultar_envios_asignados(self) -> None:

        """
            El método consultar_envios_asignados usa un bucle para buscar en la lista de envios, los que cumplan las siguientes caracteristicas:
            1. Su estado es 3(en transito) o 4(en reparto) y 2. la id del mensajero asociado es igual a la id del usuario actual
            Si se cumple todo esto el programa entonces despliega informacion varia del envio

            si no encuentra ningun envio que cumpla dichas caracteristicas, el programa le comunica al usuario que aun no tiene envios asignados

            Autor: Ian Forero

            Fecha de creación: 9/11/2026

        """

        cont = 0
        print("\n ## ENVÍOS ASIGNADOS: ##\n")
        for i in range (len(self.lista_envios)):
            if self.lista_envios[i] != None:
                if ( self.lista_envios[i].estado == Envio.ESTADO_TRANSITO or self.lista_envios[i].estado == Envio.ESTADO_REPARTO )  and ( self.lista_envios[i].mensajero.id_usuario == self.lista_usuarios[self.usuario_actual].id_usuario ):
                    cont += 1

                    print(f"\nEnvio {cont}: \n")
                    print(f"Nombre del cliente asociado: {self.lista_envios[i].cliente.nombre}")
                    print(f"Nombre del repartidor asociado: {self.lista_envios[i].mensajero.nombre}")
                    print(f"Nombre del destinatario: {self.lista_envios[i].nombre_destinatario}")
                    print(f"Peso del paquete: {self.lista_envios[i].peso_paquete}")
                    print(f"Alto del paquete: {self.lista_envios[i].alto}")
                    print(f"Ancho del paquete: {self.lista_envios[i].ancho}")
                    print(f"Largo del paquete: {self.lista_envios[i].largo}")
                    print(f"Valor declarado: {self.lista_envios[i].valor_declarado}")
                    if self.lista_envios[i].tipo_envio == Envio.TIPO_ESTANDAR:
                        print("Tipo de envio: estandar")
                    else:
                        print("Tipo de envio: express")

                    txt = "Estado: "
                    print(f"Zona asociada: {self.lista_envios[i].zona.nombre}")
                    match self.lista_envios[i].estado:
                        case Envio.ESTADO_REGISTRADO:
                            txt += "Registrado"
                        case Envio.ESTADO_REBICIDO_BODEGA:
                            txt += "Recibido en bodega"
                        case Envio.ESTADO_TRANSITO:
                            txt += "En transito"
                        case Envio.ESTADO_REPARTO:
                            txt += "En reparto"
                        case Envio.ESTADO_ENTREGADO:
                            txt += "Entregado"
                        case Envio.ESTADO_DEVUELTO:
                            txt += "Devuelta"
                        case Envio.ESTADO_CANCELADO:
                            txt += "Cancelada"
                    print(txt)
                    print(f"Id del envio: {self.lista_envios[i].id_envio}")
                    print(f"Costo del envio: {self.lista_envios[i].costo_envio}")
                    if self.lista_envios[i].usa_seguro:
                        print("El envio dispone de seguro")
                        print(f"El valor del seguro es de: {self.lista_envios[i].valor_seguro}")
                    else:
                        print("El envio no dispone de seguro")

        if cont == 0:
            print("\nAÚn no tiene envios asignados\n")



    def consultar_entregas_realizadas(self) -> None:

        """
            El método consultar_entregas_realizadas revisa mediante un bucle la lista de envíos y selecciona aquellos cuyo id corresponda con el del mensajero
            que está interactuando (el usuario actual) y además su estado sea entregada(5) o devuelta(6), y de las seleccionadas despliega información sobre dicho envío.
            Si no encuentra ningún envío, despliega el mensaje de que no hay entregas realizadas

            Autor: Alex Ramos

            Fecha de creación: 10/11/2026
        """

        cont:int = 0

        print("\n ## ENTREGAS REALIZADAS: ##\n")
        for i in range(len(self.lista_envios)):
            # Alex: agregué self.lista_envios[i].mensajero != None
            if (self.lista_envios[i] != None and self.lista_envios[i].mensajero != None):
                if((self.lista_usuarios[self.usuario_actual].id_usuario == self.lista_envios[i].mensajero.id_usuario) and (self.lista_envios[i].estado == Envio.ESTADO_ENTREGADO or self.lista_envios[i].estado == Envio.ESTADO_DEVUELTO)):
                    cont += 1
                    print(f"Entrega {cont}")
                    print(f"Nombre del repartidor asociado: {self.lista_envios[i].mensajero.nombre}")
                    print(f"Nombre del destinatario: {self.lista_envios[i].nombre_destinatario}")
                    print(f"Dirección del destinatario: {self.lista_envios[i].direccion_destinatario}")
                    print(f"Teléfono del destinatario: {self.lista_envios[i].telefono_destinatario}")

                    if self.lista_envios[i].tipo_envio == Envio.TIPO_ESTANDAR:
                        print("Tipo de envio: estandar")
                    else:
                        print("Tipo de envio: express")

                    print(f"Zona asociada: {self.lista_envios[i].zona.nombre}")

                    txt = "Estado: "
                    match self.lista_envios[i].estado:
                        case Envio.ESTADO_ENTREGADO:
                            txt += "Entregado"
                        case Envio.ESTADO_DEVUELTO:
                            txt += "Devuelto"
                    print(txt)

                    print(f"Id del envio: {self.lista_envios[i].id_envio}")
                    print(f"costo del envio: {self.lista_envios[i].costo_envio}")
                    if self.lista_envios[i].usa_seguro:
                        print("El envio dispone de seguro")
                        print(f"El valor del seguro es de: {self.lista_envios[i].valor_seguro}")
                    else:
                        print("El envio no dispone de seguro")

                    print("\nHistoriales asocidados al envío: ")
                    for j in range(len(self.lista_envios[i].historiales)):
                        if (self.lista_envios[i].historiales[j] != None):
                            print(f"Historial {j+1}: ")
                            print(f"\t Fecha: {self.lista_envios[i].historiales[j].fecha}")
                            print(f"\t Observación: {self.lista_envios[i].historiales[j].observacion}")

                            if (self.lista_envios[i].historiales[j].entrega_fallida):
                                print("\t Entrega fallida")
                            else:
                                print(f"\t Nombre persona que recibe: {self.lista_envios[i].historiales[j].nombre_persona_recibe}")
                                print(f"\t Documento persona que recibe: {self.lista_envios[i].historiales[j].documento_persona_recibe}")

        if (cont == 0):
            print("\nNo hay entregas realizadas actualmente")



    def generar_reporte_total_recaudado_zona(self) -> None:

        """
            El método generar_reporte_total_recaudado_zona ...

            Autor: Ashley Zapata

            Fecha de creación:

        """

        total : float = 0
        fi = None
        ff = None

        while (True):
                try:
                    fecha_inicial:str = input("\nIngrese la fecha inicial (AAAA-MM-DD): ")
                    fi = dt.datetime.strptime(fecha_inicial, "%Y-%m-%d").date()
                    break
                except:
                    print("Formato de fecha incorrecto AAAA-MM-DD")

        while (True):
                try:
                    fecha_final:str = input("\nIngrese la fecha final (AAAA-MM-DD): ")
                    ff = dt.datetime.strptime(fecha_final, "%Y-%m-%d").date()
                    if ff >= fi:
                        break
                    else:
                        print("La fecha final debe ser mayor o igual a la inicial")
                except:
                    print("Formato de fecha incorrecto AAAA-MM-DD")

        no_zona = True
        self.consultar_zona()
        while (no_zona):
            zona_reporte:str = input("Zona para hacer reporte: ")
            for i in range(len(self.lista_zonas)):
                if self.lista_zonas[i] != None:
                    if self.lista_zonas[i].nombre.lower() == zona_reporte.lower():
                        no_zona = False
                        break
            if no_zona:
                print("Zona no encontrada\n")
                resp = input("Continuar si o no: ")
                if resp.lower() == "no":
                    return

        cuantos: int = 0
        for i in range(len(self.lista_envios)):
            if self.lista_envios[i] != None:
                if self.lista_envios[i].zona.nombre.lower() == zona_reporte.lower():
                    if self.lista_envios[i].estado == Envio.ESTADO_ENTREGADO:
                        fe = self.lista_envios[i].fecha_entrega_realizada
                        if fe != None:
                            if fi <= fe <= ff:
                                total += self.lista_envios[i].costo_envio
                                cuantos += 1
                    elif self.lista_envios[i].estado == Envio.ESTADO_DEVUELTO:
                        fe = self.lista_envios[i].fecha_envio_devuelto #error
                        if fe != None:
                            if fi <= fe <= ff:
                                total += self.lista_envios[i].costo_envio #comprobar lo de cargo adicional dentro de costo envio
                                cuantos += 1

        if cuantos > 0:
            print(f"\nTotal recaudado por zona")
            print(f"Zona elegida: {zona_reporte}")
            print(f"Desde {fi} hasta {ff}")
            print(f"Total del envíos calculados (entregados/devueltos): {cuantos}")
            print(f"Total recaudado: ${total}")
        else:
            print(f"No se encontraron envíos entregados/devueltos en el rango de fechas elegido (desde {fi} hasta {ff}) en la zona {zona_reporte}")


    def generar_reporte_porcentaje_devoluciones(self) -> None:

        """
            El método generar_reporte_porcentaje_devoluciones pide al usuario el nombre de la zona cuyo porcentaje de devoluciones
            desea ver, y luego busca por el arreglo de envios para encontrar envios creados. Una vez los encuentra, le suma 1 al contador de
            envios, y luego usa un condicional para ver si dicho envio esta en estado devuelto, y en caso de estarlo le suma un 1 al contador
            de envios devueltos.

            En caso de no encontrar la zona suministrada, se le comunica al usuario y se le pide si quiere volver a intentar.
            En caso de que el arreglo de envios no tenga envios, se le comunica al usuario que no hay envios y se rompe el ciclo

            Autor: Ian Forero

            Fecha de creación: 13/11/2026

        """

        num_envios:int = 0
        num_envios_devueltos:int = 0
        not_found = True


        while not_found:
            while True:
                try:
                    zona_devolucion = input("Digite el nombre de la zona para el reporte de devoluciones: ")
                    break
                except:
                    print("Error, tipo de dato incorrecto")

            for i in range(len(self.lista_zonas)):
                if self.lista_zonas[i] != None:
                    if self.lista_zonas[i].nombre.lower() == zona_devolucion.lower():
                        not_found = False
            continuar = ""
            if not_found:
                continuar = input("Error, no se encontro ninguna zona con el nombre dado. desea volver a intentar? (si/no)")
                if continuar.lower() == "no":
                    not_found = False
            else:
                for i in range(len(self.lista_envios)):
                    if self.lista_envios[i] != None:
                        if self.lista_envios[i].zona.nombre.lower() == zona_devolucion.lower():
                            num_envios += 1
                            if self.lista_envios[i].estado == Envio.ESTADO_DEVUELTO:
                                num_envios_devueltos += 1

            if num_envios > 0:
                print(f"El porcentaje de envios devueltos en la zona {zona_devolucion} es del {(num_envios_devueltos/num_envios)*100}% ({num_envios_devueltos} envios devueltos frente a {num_envios} envios)")
            else:
                if continuar == "":
                    print("Aun no hay envios. ")
                    break

        return None


    def generar_reporte_mensajeros_mas_exitosos(self) -> None:

        """
            El método generar_reporte_mensajeros_mas_exitosos pide al administrador un año y un mes especifico, con base en esto busca aquellos envíos cuyo estado
            estado sea entregado y la fecha de entrega realizada corresponda con el año y el mes solicitado, y al mensajero asociado a este envío le suma un envío
            exitoso, y ademas agrega al arreglo de mensajeros a este mensajero asociado al envío, luego organiza el arreglo mediante Bubble Sort, luego despliega
            en orden descendente estos mensajeros junto al número de entregas exitosas que tienen; luego de esto reinicia el atributo para las entregas exitosas a 0
            para cada mensajero.

            Autor: Alex Ramos

            Fecha de creación: 10/11/2026

        """

        if (self.cantidad_mensajeros > 0):

            no_mensajeros_exitosos:bool = True
            mensajero_no_agregado:bool = True
            indice_mensajero:int = 0
            while (True):
                try:
                    anno_solicitado:int = int(input("\nIngrese el año solicitado: "))
                    if (anno_solicitado > 0):
                        break
                    else:
                        print("El año debe ser un valor positivo")
                except:
                    print("Error: tipo de dato incorrecto")

            while (True):
                try:
                    mes_solicitado:int = int(input("\nIngrese el mes solicitado (el número): "))
                    if (mes_solicitado >= 1 and mes_solicitado <= 12):
                        break
                    else:
                        print("El valor no corresponde a un mes, tiene que ser un número entr 1 y 12")
                except:
                    print("Error: tipo de dato incorrecto")

            lista_mensajeros = np.full((self.cantidad_mensajeros), fill_value= None, dtype=Usuario)

            for i in range(len(self.lista_envios)):
                if (self.lista_envios[i] != None):
                    if((self.lista_envios[i].estado == Envio.ESTADO_ENTREGADO) and (self.lista_envios[i].fecha_entrega_realizada.year == anno_solicitado and self.lista_envios[i].fecha_entrega_realizada.month == mes_solicitado)):

                        for j in range(len(lista_mensajeros)):
                            mensajero_no_agregado = True
                            if (lista_mensajeros[j] == self.lista_envios[i].mensajero):
                                mensajero_no_agregado = False
                                break

                        if (mensajero_no_agregado):
                            lista_mensajeros[indice_mensajero] = self.lista_envios[i].mensajero
                            self.lista_envios[i].mensajero.cantidad_entregas_exitosas = 0
                            no_mensajeros_exitosos = False
                            indice_mensajero += 1
                        self.lista_envios[i].mensajero.cantidad_entregas_exitosas +=1

            lista_mensajeros_ordenada = lista_mensajeros.copy()
            n = len(lista_mensajeros)

            for i in range(n-1):
                if(lista_mensajeros[i] != None):
                    for j in range(i+1,n):
                        if lista_mensajeros_ordenada[j] != None:
                            if (lista_mensajeros_ordenada[j].cantidad_entregas_exitosas > lista_mensajeros_ordenada[i].cantidad_entregas_exitosas):
                                aux = lista_mensajeros_ordenada[i]
                                lista_mensajeros_ordenada[i] = lista_mensajeros_ordenada[j]
                                lista_mensajeros_ordenada[j] = aux

            #se cambio el < en el condicional del sort por un > para que entregara la lista de mayor a menor
            if (no_mensajeros_exitosos):
                print(f"Ningún mensajero cuenta con entregas exitosas en {anno_solicitado}/{mes_solicitado} (año/mes)")
            else:
                print(f"Mensajeros con mas entregas exitosas en {anno_solicitado}/{mes_solicitado} (año/mes) : \n")
                for i in range(n):
                    if (lista_mensajeros[i] != None):
                        print(f"\t{i+1}.{lista_mensajeros_ordenada[i].nombre} con {lista_mensajeros_ordenada[i].cantidad_entregas_exitosas} entrega/s exitosa/s")
        #se cambio de lista_mensajeros[i] a lista_mensajeros_ordenada[i]
        else:
            print("\nNo hay mensajeros actualmente")


    def generar_reporte_envios_retrasados(self) -> None:

        """
            El método generar_reporte_guias_retrasadas mediante un ciclo selecciona los envíos que aún no hayan sido entregados, devueltos o cancelados, y además
            la fecha de entregada estimada ya paso, luego despliega la informacíon de aquellos envíos seleccionados

            Autor: Alex Ramos

            Fecha de creación: 10/11/2026

        """

        cont:int = 0
        hoy = dt.date.today()

        for i in range(len(self.lista_envios)):
            if (self.lista_envios[i] != None):
                if ((self.lista_envios[i].estado < Envio.ESTADO_ENTREGADO) and (hoy > self.lista_envios[i].fecha_estimada_entrega)):
                    cont +=1

                    print(f"\nEnvío atrasado {cont}\n")
                    print(f"\tNombre del cliente asociado: {self.lista_envios[i].cliente.nombre}")
                    print(f"\tId del envio: {self.lista_envios[i].id_envio}")
                    print(f"\tNombre del destinatario: {self.lista_envios[i].nombre_destinatario}")

                    if self.lista_envios[i].tipo_envio == Envio.TIPO_ESTANDAR:
                        print("\tTipo de envio: estandar")
                    else:
                        print("\tTipo de envio: express")

                    print(f"\tZona asociada: {self.lista_envios[i].zona.nombre}")

                    txt = "Estado: "
                    match self.lista_envios[i].estado:
                        case Envio.ESTADO_REGISTRADO:
                            txt += "Registrado"
                        case Envio.ESTADO_REBICIDO_BODEGA:
                            txt += "Recibido en bodega"
                        case Envio.ESTADO_TRANSITO:
                            txt += "En transito"
                        case Envio.ESTADO_REPARTO:
                            txt += "En reparto"
                    print(f"\t{txt}")

                    if self.lista_envios[i].estado != Envio.ESTADO_CANCELADO:
                        if self.lista_envios[i].estado >= Envio.ESTADO_TRANSITO:
                            print(f"\tMensajero asignado: {self.lista_envios[i].mensajero.nombre}")
                        print(f"\tCosto del envio: {self.lista_envios[i].costo_envio}")

                    print(f"\tFecha estimada de entrega: {self.lista_envios[i].fecha_estimada_entrega}")


        if (cont == 0):
            print("No hay envíos retrasados")


    def generar_reporte_total_recaudado_seguros(self) -> None:

        """
            El método generar_reporte_total_recaudado_seguros acumula en la variable recaudado_seguro el valor correspondiente
            al seguro de cada guía y luego imprime este valor

            Autor: Alex Ramos

            Fecha de creación: 10/11/2026

        """
        recaudado_seguro:float = 0.0

        for i in range(len(self.lista_envios)):
            if (self.lista_envios[i] != None):
                recaudado_seguro += self.lista_envios[i].valor_seguro
        print(f"\nTotal recaudado por concepto de seguros: ${recaudado_seguro}")


    def mostrar_menu_cliente(self) -> None:

        """
            El método mostrar_menu_cliente despliega las opciones para el usuario de tipo Cliente

            Autor: Alex Ramos

            Fecha de creación: 20/11/2026

        """

        salir_cliente:str = "no"
        opc_cliente = 0
        while (salir_cliente.lower() != "si"):
            while(True):
                print("\n## MENÚ DE OPCIONES ##\n")
                try:
                    opc_cliente = int(input(f"\nBuenos dias {self.lista_usuarios[self.usuario_actual].nombre}, que desea hacer: \n1.Revisar mi historial de envios\n2.Consultar zonas de envio\n3.Crear envio\n4.Consultar seguimiento de envio\n5.Cancelar envio\n6.Cerrar sesion\n"))
                    break
                except:
                    print("Error, tipo de dato incorrecto.")

            match(opc_cliente):

                # Opción 1.Revisar mi historial de envios
                case 1:
                    self.revisar_historial_envios()

                # Opción 2.Consultar zonas de envio
                case 2:
                    self.consultar_zona()

                # Opción 3.Crear envio
                case 3:
                #este caso primero muestra las zonas disponibles y luego usa un bucle for para buscar en la lista de envios una casilla vacia.
                #luego, cuando se encuentra se crea el envio en esa zona y se le aplica la funcion "registrar envio". Ademas,
                #le asigna al envio el usuario actual y si dice correctamente el nombre de una zona, tambien se le asigna la zona al envio

                    self.consultar_zona()
                    cont:int = 1

                    Error = True
                    envios_llenos:bool = True

                    if (cont > 0):
                        for i in range (len(self.lista_envios)):
                            if self.lista_envios[i] == None:
                                print("Encontro un envio vacio")
                                envios_llenos = False
                                self.lista_envios[i] = Envio()
                                self.lista_envios[i].id_envio = i
                                self.lista_envios[i].cliente = self.lista_usuarios[self.usuario_actual]
                                self.lista_envios[i].zona = Zona()

                                #Este while funciona mientras pase almenos una de 2 cosas:
                                #1. Mientras el nombre dado por el usuario no concuerde con ninguna zona de la lista de zonas
                                #2. Mientras la zona seleccionada este marcada como inactiva (atributo activa como false)
                                while Error:
                                    cont = 0
                                    self.lista_envios[i].zona.nombre = input("Digite el nombre asociado a la zona en la que se hara el envio: ")
                                    for j in range(len(self.lista_zonas)):
                                        if self.lista_zonas[j] != None:
                                            if (self.lista_envios[i].zona.nombre.lower() == self.lista_zonas[j].nombre.lower()):
                                                cont +=1

                                                if self.lista_zonas[j].activa:
                                                    self.lista_envios[i].zona = self.lista_zonas[j]
                                                    self.lista_envios[i].registrar_envio()
                                                    print ("\nEl Envío se creó exitosamente.\n")
                                                    Error = False
                                                    break
                                                else:
                                                    print("\nError: zona inactiva. Intente nuevamente \n")
                                                    break
                                    if cont == 0:
                                        print("No se encontro ninguna zona con ese nombre")

                                # Guarda en el archivo los datos de los envíos
                                if (not self.guardar_datos(self.lista_envios, self.ARCHIVO_ENVIOS)):
                                    print("No se pudo guardar el archivo de envios")

                                break

                    if (envios_llenos):
                        print("Limite de envíos superados en la app ")

                # Opción 4.Consultar seguimiento de envio
                case 4:
                    self.consultar_seguimiento_envio()


                # Opción 5.Cancelar envio
                case 5:
                    cont : int = 0
                    print("\n## Cancelar envío ##\n")

                    # Alex: Agregué que muestré el historial de envíos antes
                    self.revisar_historial_envios()

                    id_cancelar = int(input("\nIngrese el ID del envío que desea cancelar: "))
                    for i in range(len(self.lista_envios)):
                        if self.lista_envios[i] != None:
                            if self.lista_envios[i].cliente.id_usuario == self.lista_usuarios[self.usuario_actual].id_usuario:
                                if self.lista_envios[i].id_envio == id_cancelar:
                                    cont += 1
                                    self.lista_envios[i].cancelar_entrega()

                                    # Guarda en el archivo los datos de los envíos
                                    if (not self.guardar_datos(self.lista_envios, self.ARCHIVO_ENVIOS)):
                                        print("No se pudo guardar el archivo de envios")

                                    break

                    if cont == 0:
                        print("No se encontró un envío con la ID ingresada asociado a su cuenta")


                # Opción 6.Cerrar sesion
                case 6:
                    salir_cliente = input("¿Desea cerrar sesión? (si/no): ")
                    if (salir_cliente.lower() == "si"):
                        print("Sesión cerrada exitosamente \n")
                        break

                # Opción por defecto
                case _:
                    print("\nError, la opcion seleccionada no existe  \n")

    def mostrar_menu_mensajero(self) -> None:

        """
            El método mostrar_menu_mensajero despliega las opciones para el usuario de tipo Mensajero

            Autor: Alex Ramos

            Fecha de creación: 20/11/2026

        """

        salir_mensajero:str = "no"
        opc_mensajero = 0
        while (salir_mensajero.lower() != "si"):
            while True:
                print("\n## MENÚ DE OPCIONES ##\n")
                try:
                    opc_mensajero = int(input(f'\nBuenos dias {self.lista_usuarios[self.usuario_actual].nombre}, que desea hacer: \n1.Registrar entrega como recibida para reparto\n2.Consultar envios asignados \n3.Registrar intentos de entrega fallidos \n4.Registrar entrega exitosa\n5.Consultar entregas realizadas \n6.Cerrar sesión\n\n'))
                    break
                except:
                    print("Error, tipo de dato incorrecto.")

            match(opc_mensajero):
                #Esta opcion le despliega al mensajero todos los envios atribuidos a el cuyo estado es "En transito(3)"
                #El objetivo es que el mensajero digite entonces la id de aquel envio que quiere registrar como recibido para
                #reparto. Si encuentra dicha id, entonces cambia el estado de ese envio a "En reparto(4)" ademas de romper el bucle,
                #y sino le comunica que no hay envio que cumpla los requisitos anteriormente mencionados con la id suministrada
                #ademas de devolverlo al inicio

                #En caso de que no haya ningun envio atribuido al mensajero con el estado de "En transito(3)", el programa se lo
                #comunica al usuario y rompe el bucle

                # Opción 1.Registrar entrega como recibida para reparto
                case 1:
                    not_found = True
                    while not_found:
                        cont = 0

                        for i in range (len(self.lista_envios)):
                            if self.lista_envios[i] != None:
                                if ( self.lista_envios[i].estado == Envio.ESTADO_TRANSITO)  and ( self.lista_envios[i].mensajero.id_usuario == self.lista_usuarios[self.usuario_actual].id_usuario ):
                                    cont += 1

                                    print(f"\nEnvio {cont}: \n")
                                    print(f"Nombre del repartidor asociado: {self.lista_envios[i].mensajero.nombre}")
                                    print(f"Nombre del destinatario: {self.lista_envios[i].nombre_destinatario}")
                                    print(f"Peso del paquete: {self.lista_envios[i].peso_paquete}")
                                    print(f"Alto del paquete: {self.lista_envios[i].alto}")
                                    print(f"Ancho del paquete: {self.lista_envios[i].ancho}")
                                    print(f"Largo del paquete: {self.lista_envios[i].largo}")
                                    print(f"Valor declarado: {self.lista_envios[i].valor_declarado}")
                                    if self.lista_envios[i].tipo_envio == Envio.TIPO_ESTANDAR:
                                        print("Tipo de envio: estandar")
                                    else:
                                        print("Tipo de envio: express")

                                    txt = "Estado: "
                                    print(f"Zona asociada: {self.lista_envios[i].zona.nombre}")
                                    match self.lista_envios[i].estado:
                                        case Envio.ESTADO_REGISTRADO:
                                            txt += "Registrado"
                                        case Envio.ESTADO_REBICIDO_BODEGA:
                                            txt += "Recibido en bodega"
                                        case Envio.ESTADO_TRANSITO:
                                            txt += "En transito"
                                        case Envio.ESTADO_REPARTO:
                                            txt += "En reparto"
                                        case Envio.ESTADO_ENTREGADO:
                                            txt += "Entregado"
                                        case Envio.ESTADO_DEVUELTO:
                                            txt += "Devuelto"
                                        case Envio.ESTADO_CANCELADO:
                                            txt += "Cancelado"
                                    print(txt)
                                    print(f"Id del envio: {self.lista_envios[i].id_envio}\n")
                        if cont ==0:
                            print('Usted no tiene envios asignados con estado "en transito"')
                            break

                        while True:
                            try:
                                id_reg_reparto = int(input("Digite la id del envio cuyo estado desea registrar como recibida para reparto: "))
                                break
                            except:
                                print("Error, tipo de dato incorrecto. ")

                        for i in range(len(self.lista_envios)):
                            if self.lista_envios[i] != None:
                                if (self.lista_envios[i].id_envio == id_reg_reparto) and ( self.lista_envios[i].estado == Envio.ESTADO_TRANSITO)  and ( self.lista_envios[i].mensajero.id_usuario == self.lista_usuarios[self.usuario_actual].id_usuario ):
                                    not_found = False
                                    self.lista_envios[i].estado = Envio.ESTADO_REPARTO
                                    print("Estado cambiado con exito.")

                                    # Guarda en el archivo los datos de los envíos
                                    if (not self.guardar_datos(self.lista_envios, self.ARCHIVO_ENVIOS)):
                                        print("No se pudo guardar el archivo de envios")

                                    break

                        if not_found:
                            print("Error, no se encontro ningun envio con la id suministrada asociado a usted")

                # Opción 2.Consultar envios asignados
                case 2:
                    self.consultar_envios_asignados()

                # Opción 3.Registrar intentos de entrega fallidos
                case 3:
                    print("\n## REGISTRO DE INTENTOS FALLIDOS ##\n")
                    self.consultar_envios_asignados()
                    while True:
                        try:
                            id_fallido = int(input("\nIngrese el ID del envío fallido: "))
                            if id_fallido >=0:
                                break
                            else:
                                print("El ID debe ser positivo")
                        except:
                            print("Tipo de dato incorrecto")

                    cont :int = 0
                    for i in range(len(self.lista_envios)):
                        if self.lista_envios[i] !=  None:
                            if(self.lista_envios[i].mensajero != None):
                                if self.lista_envios[i].mensajero.id_usuario == self.lista_usuarios[self.usuario_actual].id_usuario:
                                    if self.lista_envios[i].id_envio == id_fallido and self.lista_envios[i].estado == Envio.ESTADO_REPARTO:
                                        cont +=1
                                        #self.consultar_envios_asignados()
                                        self.lista_envios[i].registrar_intentos_fallidos()

                                        # Guarda en el archivo los datos de los envíos
                                        if (not self.guardar_datos(self.lista_envios, self.ARCHIVO_ENVIOS)):
                                            print("No se pudo guardar el archivo de envios")

                                        break
                    if cont == 0:
                        print(f"No hay envíos registrados a su nombre con la ID {id_fallido} ")

                #Opción 4.Registrar entrega exitosa
                case 4:
                    #Este caso busca otra vez por todos los envios que tengan al mensajero actual asociado, y que
                    #tengan el estado como 4(en reparto). Luego le pregunta al usuario por la id del envio que desea registrar
                    #como entregado. Si esta id coincide con la id de un envio que cumpla las condiciones previamente establecidas,
                    #Entonces llama al metodo de registrar entrega exitosa de envio

                    #en caso de no encontrar la id, se le comunica al usuario que no hay una id que coincida. Si no tiene ningun envio
                    #atribuido con estado = 4, entonces se le comunica al usuario y se rompe el bucle
                    not_found = True
                    while not_found:
                        cont = 0

                        for i in range (len(self.lista_envios)):
                            if self.lista_envios[i] != None:
                                if ( self.lista_envios[i].estado == Envio.ESTADO_REPARTO)  and ( self.lista_envios[i].mensajero.id_usuario == self.lista_usuarios[self.usuario_actual].id_usuario ):
                                    cont += 1

                                    print(f"\nEnvio {cont}: \n")
                                    print(f"Nombre del repartidor asociado: {self.lista_envios[i].mensajero.nombre}")
                                    print(f"Nombre del destinatario: {self.lista_envios[i].nombre_destinatario}")
                                    print(f"Peso del paquete: {self.lista_envios[i].peso_paquete}")
                                    print(f"Alto del paquete: {self.lista_envios[i].alto}")
                                    print(f"Ancho del paquete: {self.lista_envios[i].ancho}")
                                    print(f"Largo del paquete: {self.lista_envios[i].largo}")
                                    print(f"Valor declarado: {self.lista_envios[i].valor_declarado}")

                                    if self.lista_envios[i].tipo_envio == Envio.TIPO_ESTANDAR:
                                        print("Tipo de envio: estandar")
                                    else:
                                        print("Tipo de envio: express")

                                    txt = "Estado: "
                                    print(f"Zona asociada: {self.lista_envios[i].zona.nombre}")
                                    match self.lista_envios[i].estado:
                                        case Envio.ESTADO_REGISTRADO:
                                            txt += "Registrado"
                                        case Envio.ESTADO_REBICIDO_BODEGA:
                                            txt += "Recibido en bodega"
                                        case Envio.ESTADO_TRANSITO:
                                            txt += "En transito"
                                        case Envio.ESTADO_REPARTO:
                                            txt += "En reparto"
                                        case Envio.ESTADO_ENTREGADO:
                                            txt += "Entregado"
                                        case Envio.ESTADO_DEVUELTO:
                                            txt += "Devuelta"
                                        case Envio.ESTADO_CANCELADO:
                                            txt += "Cancelada"
                                    print(txt)
                                    print(f"Id del envio: {self.lista_envios[i].id_envio}")

                        if cont == 0:
                            print('Usted no tiene envios asignados con estado "en reparto"')
                            break

                        while True:
                            try:
                                id_ent_exitosa = int(input("Digite la id del envio cuya entrega exitosa desea registrar: "))
                                break
                            except:
                                print("Error, tipo de dato incorrecto. ")

                        for i in range(len(self.lista_envios)):
                            if self.lista_envios[i] != None:
                                if (self.lista_envios[i].id_envio == id_ent_exitosa) and ( self.lista_envios[i].estado == Envio.ESTADO_REPARTO)  and ( self.lista_envios[i].mensajero.id_usuario == self.lista_usuarios[self.usuario_actual].id_usuario ):
                                    not_found = False
                                    self.lista_envios[i].registrar_entrega_exitosa()
                                    print('Envio registrado como "entregado" de forma satisfactoria. ')
                                    #Alex: Ya se resta en registrar_entrega_exitosa
                                    # self.lista_envios[i].mensajero.cant_envas -= 1

                                    # Guarda en el archivo los datos de los envíos
                                    if (not self.guardar_datos(self.lista_envios, self.ARCHIVO_ENVIOS)):
                                        print("No se pudo guardar el archivo de envios")

                                    break

                        if not_found:
                            print("Error, no se encontro ningun envio con la id suministrada asociado a usted")

                # Opción 5.Consultar entregas realizadas
                case 5:
                    self.consultar_entregas_realizadas()

                #Opción 6.Consultar entregas realizadas
                case 6:
                    salir_mensajero = input("¿Desea cerrar sesión? (si/no): ")
                    if (salir_mensajero.lower() == "si"):
                        print("Sesión cerrada exitosamente \n")
                        break
                #Opción por defecto
                case _:
                    print("\nError, la opcion seleccionada no existe  \n")


    def mostrar_menu_operador(self) -> None:

        """
            El método mostrar_menu_operador despliega las opciones para el usuario de tipo Operador de bodega

            Autor: Alex Ramos

            Fecha de creación: 20/11/2026

        """

        salir_operador:str = "no"
        opc_operador = 0
        while (salir_operador.lower() != "si"):
            while True:
                print("\n## MENÚ DE OPCIONES ##\n")
                try:
                    opc_operador = int(input(f'\nBuenos dias {self.lista_usuarios[self.usuario_actual].nombre}, que desea hacer: \n1.Registrar envío como recibido en bodega \n2.Actualizar datos de un envío \n3.Despachar envío\n4.Cerrar sesion\n\n'))
                    break
                except:
                    print("Error, tipo de dato incorrecto.")

            match(opc_operador):

                #Esta opcion le despliega al operador todos los envios en estado registrado junto con sus ids. El objetivo
                #es que el operador entonces elija la id de una de estas, y al hacerlo el programa cambia su estado a
                #"Recibido en bodega". De no encontrar un envio con la id seleccionada el programa se lo comunica al usaurio

                # Opción 1.Registrar envío como recibido en bodega
                case 1:
                    count = 0

                    for i in range(len(self.lista_envios)):
                        if self.lista_envios[i] != None:
                            if self.lista_envios[i].estado == Envio.ESTADO_REGISTRADO:
                                count +=1
                                if (count == 1):
                                    print("\n## LISTA DE ENVÍOS ##")
                                print(f'\nEnvío {count}:')
                                print(f'Cliente: {self.lista_envios[i].cliente.nombre}')
                                print(f'Peso del paquete: {self.lista_envios[i].peso_paquete}')
                                print(f'Largo del paquete {self.lista_envios[i].largo}')
                                print(f'Alto del paquete: {self.lista_envios[i].alto}')
                                print(f'Ancho del paquete: {self.lista_envios[i].ancho}')
                                print(f'Id del paquete: {self.lista_envios[i].id_envio}\n')

                    if count > 0:
                        while True:
                            try:
                                id_registro = int(input("Digite la id del paquete que desea registrar: \n"))
                                if id_registro >= 0:
                                        break
                                else:
                                    print("Error, las ids solo pueden ser positivas")
                            except:
                                print("Error, tipo de dato incorrecto.\n")

                        not_found = True
                        for i in range(len(self.lista_envios)):
                            if self.lista_envios[i] != None:
                                if self.lista_envios[i].id_envio == id_registro and self.lista_envios[i].estado == Envio.ESTADO_REGISTRADO:
                                    self.lista_envios[i].estado = Envio.ESTADO_REBICIDO_BODEGA
                                    print("Envío registrado exitosamente. \n")
                                    not_found = False

                                    # Guarda en el archivo los datos de los envíos
                                    if (not self.guardar_datos(self.lista_envios, self.ARCHIVO_ENVIOS)):
                                        print("No se pudo guardar el archivo de envios")

                                    break

                        if not_found:
                            print('No hay envíos existentes en estado "registrado" con la id suministrada. \n')
                    else:
                        print('No hay envíos en estado "registrado"')

                    #Este caso tambien desplega una lista de envios, solo que estos envios deben tener el estado de "recibido en
                    #bodega". De igual forma que el anterior, pide la id de uno de los envios, y al encontrar un envio con dicha
                    #id llama al metodo de actualizar_datos. De no encontrar envio con la id suministrada, el programa se lo
                    #comunica al usuario

                #Opción 2.Actualizar datos de un envío
                case 2:
                    count = 0
                    for i in range(len(self.lista_envios)):
                        if self.lista_envios[i] != None:
                            if self.lista_envios[i].estado == Envio.ESTADO_REBICIDO_BODEGA:
                                count +=1
                                print(f'\nEnvío {count}:')
                                print(f'Cliente: {self.lista_envios[i].cliente.nombre}')
                                print(f'Peso del paquete: {self.lista_envios[i].peso_paquete}')
                                print(f'Largo del paquete {self.lista_envios[i].largo}')
                                print(f'Alto del paquete: {self.lista_envios[i].alto}')
                                print(f'Ancho del paquete: {self.lista_envios[i].ancho}')
                                print(f'Id del paquete: {self.lista_envios[i].id_envio}')

                    if (count > 0):
                        id_cambio:int
                        while True:
                            try:
                                id_cambio = int(input("digite la id del paquete cuyos datos desea actualizar: \n"))
                                if id_cambio >= 0:
                                    break
                                else:
                                    print("Error, las ids solo pueden ser positivas")
                            except:
                                print("Error, tipo de dato incorrecto.\n")

                        for i in range(len(self.lista_envios)):
                            if self.lista_envios[i] != None:
                                if self.lista_envios[i].estado == Envio.ESTADO_REBICIDO_BODEGA:
                                    if self.lista_envios[i].id_envio == id_cambio:
                                        self.lista_envios[i].actualizar_datos()
                                        count = 0

                                        # Guarda en el archivo los datos de los envíos
                                        if (not self.guardar_datos(self.lista_envios, self.ARCHIVO_ENVIOS)):
                                            print("No se pudo guardar el archivo de envios")

                                        break
                        if count != 0:
                            print("No se encontro ningún envío registrado en bodega con la id registrada.\n ")
                    else:
                        print("No hay ninguna guia registrada en bodega por el momento. \n")

                # Opción 3.Despachar envío
                case 3:
                    self.despachar_envio()

                    # Guarda en el archivo los datos de los usuarios
                    if (not self.guardar_datos(self.lista_usuarios, self.ARCHIVO_USUARIOS)):
                        print("No se pudo guardar el archivo de usuarios")

                    # Guarda en el archivo los datos de los envíos
                    if (not self.guardar_datos(self.lista_envios, self.ARCHIVO_ENVIOS)):
                        print("No se pudo guardar el archivo de envios")

                # Opción 4.Cerrar sesion
                case 4:
                    salir_operador = input("¿Desea cerrar sesión? (si/no): ")
                    if (salir_operador.lower() == "si"):
                        print("Sesión cerrada exitosamente \n")
                        break

                # Opción por defecto
                case _:
                    print("\nError, la opcion seleccionada no existe  \n")


    def mostrar_menu_administrador(self) -> None:

        """
            El método mostrar_menu_administrador despliega las opciones para el usuario de tipo Administrador

            Autor: Alex Ramos
            Fecha de creación: 20/11/2026

        """

        salir_admin:str = "no"
        opc_admin = 0

        while (salir_admin.lower() != "si"):
            while True:
                print("\n## MENÚ DE OPCIONES ##\n")
                try:
                    opc_admin = int(input(f"\nBuenos dias {self.lista_usuarios[self.usuario_actual].nombre}, que desea hacer: \n1.Registrar una zona\n2.Actualizar zona\n3.Registrar un usuario \n4.Generar reporte del total recaudado seguros \n5.Generar reporte de envios retrasados \n6.Generar reporte de mensajeros más exitosos \n7.Generar reporte de porcentaje de envios devueltos \n8.Generar reporte recaudado por zona \n9.Mostrar usuarios registrados \n10.Mostrar información de todos los envíos \n11.Mostrar información de zonas registradas \n12.Actualizar información de usuario \n13.Cerrar sesion\n"))
                    break
                except:
                    print("Error, tipo de dato incorrecto.")

            match(opc_admin):

                # Opción 1.Registrar una zona
                case 1:
                    #Este caso busca dentro del arreglo de zonas un "cajon" vacio. Si lo encuentra, crea una zona y llama al metodo
                    #registrar_zona.
                    #Si no lo encuentra esto significa que el arreglo de zonas esta lleno, por lo que le comunica al admin que alcanzo el
                    #limite de zonas
                    not_found = True
                    for i in range(len(self.lista_zonas)):
                        if self.lista_zonas[i] == None and not_found:
                            self.lista_zonas[i] = Zona()
                            self.lista_zonas[i].registrar_zona()
                            print("\n## Zona registrada exitosamente ##\n")
                            not_found = False

                            # Guarda en el archivo los datos de las zonas
                            if (not self.guardar_datos(self.lista_zonas, self.ARCHIVO_ZONAS)):
                                print("No se pudo guardar el archivo de zonas")

                    if not_found == True:
                        print("Error: Limite de zonas alcanzado")

                # Opción 2.Actualizar zona
                #Este caso despliega las zonas disponibles y si existen zonas le pregunta al administrador que atributo desea actualizar
                #y asigna los nuevos valores a los atributos
                case 2:
                    cont:int = 0
                    self.consultar_zona()

                    for i in range(len(self.lista_zonas)):
                        if self.lista_zonas[i] != None:
                            cont += 1
                            break
                            #puede haber un break no?

                    if(cont > 0):
                        not_found = True
                        continuar = True
                        resp:str

                        while(not_found and continuar):

                            zona_actualizar:str = input("Ingrese el nombre de la zona que desea actualizar: ")

                            for i in range(len(self.lista_zonas)):
                                if self.lista_zonas[i] != None:
                                    if self.lista_zonas[i].nombre.lower() == zona_actualizar.lower():
                                        self.lista_zonas[i].actualizar_zona()
                                        not_found = False

                                        # Guarda en el archivo los datos de las zonas
                                        if (not self.guardar_datos(self.lista_zonas, self.ARCHIVO_ZONAS)):
                                            print("No se pudo guardar el archivo de zonas")

                                        break

                            if not_found == True:
                                print("El nombre proporcionado no corresponde a ninguna zona")
                                resp = input("¿Desea salir del apartado actualizar zona? (si/no) ")
                                if resp.lower() == "si":
                                    continuar = False

                # Opción 3.Registrar un usuario
                case 3:
                    self.registrar_usuario()

                    # Guarda en el archivo los datos de los usuarios
                    if (not self.guardar_datos(self.lista_usuarios, self.ARCHIVO_USUARIOS)):
                        print("No se pudo guardar el archivo de usuarios")

                # Opción 4.Generar reporte del total recaudado seguros
                case 4:
                    self.generar_reporte_total_recaudado_seguros()

                # Opción 5.Generar reporte de envios retrasados
                case 5:
                    self.generar_reporte_envios_retrasados()

                # Opción 6.Generar reporte de mensajeros más exitosos
                case 6:
                    self.generar_reporte_mensajeros_mas_exitosos()

                # Opción 7.Generar reporte de porcentaje de envios devueltos
                case 7:
                    self.generar_reporte_porcentaje_devoluciones()

                # Opción 8.Generar reporte recaudado por zona
                case 8:
                    self.generar_reporte_total_recaudado_zona()

                # Opción 9.Mostrar usuarios registrados
                case 9:
                    print("\n ## INFORMACIÓN DE LOS USUARIOS ##")
                    for i in range(len(self.lista_usuarios)):
                        if(self.lista_usuarios[i] != None):
                            self.lista_usuarios[i].mostrar_informacion_usuario()

                # Opción 10.Mostrar información de todos los envíos
                case 10:
                    cont:int = 0
                    print("\n ## INFORMACIÓN DE LOS ENVÍOS ##")
                    for i in range(len(self.lista_envios)):
                        if(self.lista_envios[i] != None):
                            cont += 1
                            print(f"\nEnvio {cont}")
                            self.lista_envios[i].mostrar_informacion_envio()

                    if (cont == 0):
                        print("No hay envíos actualmente")

                # Opción 11.Mostrar información de zonas registradas
                case 11:
                    self.consultar_zona()

                # Opción 12.Actualizar datos de usuario
                case 12:
                    self.actualizar_datos_usuario()

                # Opción 13.Cerrar sesión
                case 13:
                    salir_admin = input("¿Desea cerrar sesión? (si/no): ")
                    if (salir_admin.lower() == "si"):
                        print("Sesión cerrada exitosamente \n")
                        break
                # Opción por defecto
                case _:
                    print("\nError, la opcion seleccionada no existe  \n")



    def main(self) -> None:

        """
            El método main da inicio a la app, maneja la lógica y despliega las opciones principales de esta

            Autor: Ian Forero

            Fecha de creación: 20/11/2026

        """

        salir_app:str = "no"
        opc:int = 0

        while (salir_app.lower() != "si"):
            self.usuario_actual = -1
            while True:
                try:
                    opc = int(input("\nBienvenido a EnviaYa \n\nQue desea hacer: \n1.Registrar cuenta\n2.Iniciar sesion\n3.Salir\n"))
                    break
                except:
                    print("Error, el valor debe ser un numero")

            #Este match de abajo funciona para dividir el funcionamiento del codigo en las ramas principales puestas arriba

            match(opc):

                # Opción 1.Registrar cuenta
                case 1:
                    self.registrar_usuario()

                    # Guarda en el archivo los datos de los usuarios
                    if (not self.guardar_datos(self.lista_usuarios, self.ARCHIVO_USUARIOS)):
                        print("No se pudo guardar el archivo de usuarios")

                    # para registrar cuenta simplemente llama a la funcion registrar_usuario

                # Opción 2.Iniciar sesion
                case 2:
                    self.iniciar_sesion()

                #Opción 3.Salir
                case 3:
                    salir_app = input("¿Desea salir de la aplicación? (si/no): ")
                    if (salir_app.lower() == "si"):
                        print("Sesión cerrada exitosamente \n")

                        # Guarda en el archivo los datos de los usuarios
                        if (not self.guardar_datos(self.lista_usuarios, self.ARCHIVO_USUARIOS)):
                            print("No se pudo guardar el archivo de usuarios")

                        # Guarda en el archivo los datos de las zonas
                        if (not self.guardar_datos(self.lista_zonas, self.ARCHIVO_ZONAS)):
                            print("No se pudo guardar el archivo de zonas")

                        # Guarda en el archivo los datos de los envíos
                        if (not self.guardar_datos(self.lista_envios, self.ARCHIVO_ENVIOS)):
                            print("No se pudo guardar el archivo de envios")
                        break

                #Opción por defecto
                case _:
                    print("\nError, la opcion seleccionada no existe  \n")

            if self.usuario_actual > -1:
                if (self.lista_usuarios[self.usuario_actual] != None):

                    match(self.lista_usuarios[self.usuario_actual].tipo_usuario):

                        # Opciones para el usuario de tipo cliente
                        case Usuario.PERFIL_CLIENTE:
                            self.mostrar_menu_cliente()

                        case Usuario.PERFIL_MENSAJERO:
                            self.mostrar_menu_mensajero()

                        case Usuario.PERFIL_OPERADOR:
                            self.mostrar_menu_operador()

                        case Usuario.PERFIL_ADMINISTRADOR:
                            self.mostrar_menu_administrador()









