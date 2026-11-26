class Historial:

    """
        La clase Historial representa el seguimiento de un envío determinado, donde guarda le fecha, observación y si la entrega fue exitosa o no,
        siendo todos estos atributos obligatorios

        ATRIBUTOS:

        fecha: Fecha de creación del historial
        observacion: Observación asociada al historial
        nombre_persona_recibe: Nombre de la persona que recibe el envío
        documento_persona_recibe: Número de documento de la persona que recibe el envío
        entrega_fallida: Valor de verdad correspondiente a como resulto la entrega del envío.
        Si la entrega fue exitosa, corresponde a False y si fue la entrega fue fallida corresponde a True

        Autor: Alex Ramos
        
        Fecha de creación: 17/10/2026

    """
    # Atributos
    fecha:str
    observacion:str
    nombre_persona_recibe:str
    documento_persona_recibe:int
    entrega_fallida:bool

    # Método constructor de la clase
    def __init__(self,fecha="",observacion="", nombre_persona_recibe="",documento_persona_recibe=0,entrega_fallida=False):
        self.fecha = fecha
        self.observacion = observacion
        self.nombre_persona_recibe = nombre_persona_recibe
        self.documento_persona_recibe = documento_persona_recibe
        self.entrega_fallida = entrega_fallida

#La idea es que si se va a armar un objeto de esta clase, se verifique primero si la entrega seria fallida o no (registrar intento de entrega fallido)

#si es el caso de que se cree en registrar intento de entrega fallido, entonces el constructor solo deberia tener la fecha, la observacion, y entrega_fallida = True

#si en el caso contrario se crea en registrar intento de entrega exitosa, entonces el constructor solo deberia tener fecha, nombre y documento de persona que recibe


