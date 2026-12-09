"""Textos exactos (PRD, sección 7.1). Los campos entre llaves los llena el código.

Reglas: ningún texto fijo contiene cifras salvo {campos} y la caducidad, que está en cifras_permitidas.
"""

SIN_DATO_ESPERA = (
    "**Sin dato de espera:** todavía no medimos cuánto se espera el {servicio} en Naranjal. "
    "No te doy minutos para no inventar una llegada."
)
PIDE_MINUTOS = (
    "No tengo la hora de llegada del {servicio}: la ATU no publica la ubicación de los buses. "
    "Te digo lo que sí sé:"
)
ORIGEN_DISTINTO = "Sale de {origen} {horario} (horario de salida, no de paso por Naranjal)."
NO_PARA = "Según el horario oficial, el {servicio} no para en Naranjal rumbo {sentido}."
NO_SE_VENCIDO = (
    "No sé. El horario que tengo del portal de la ATU se leyó el {fecha} y ya tiene más de {dias} días, "
    "y prefiero no darte un dato que puede haber cambiado. Estoy actualizándolo; vuelve a preguntarme en un rato."
)
FERIADO = (
    "Hoy es feriado ({nombre}), así que el Metropolitano funciona con horario de domingo y feriados: "
    "no operan todas las líneas, solo algunas. Te cuento cuáles te sirven:"
)
NO_SE_NO_ENTENDIDO = (
    "No sé qué servicio buscas. Puedo decirte si un servicio del Metropolitano está operando en Naranjal "
    "y qué alternativas hay, o si funcionan el Metro de Lima, un corredor o un alimentador. Ejemplo: '¿pasa el SX?' o '¿funciona el corredor rojo?'"
)
FUERA_ALCANCE = "Por ahora solo respondo por el Terminal Naranjal. Para otras estaciones no tengo datos verificados."
OTRO_TEMA = (
    "Solo respondo sobre transporte público de Lima: el Metropolitano en el Terminal Naranjal, el Metro de Lima, "
    "los corredores y los alimentadores. Ejemplo: '¿pasa el SX?' o '¿funciona el metro?'"
)
RANGO = (
    "Intervalo entre buses medido: entre {minimo} y {maximo} min, según {n} intervalos medidos por TransportPublic "
    "en Naranjal ({desde} al {hasta}). Es lo que medimos, no una predicción."
)
ACLARACION_SERVICIO = "¿Qué servicio esperas? Por ejemplo: A, B, EX2, SX o SXN."
IMAGEN = "(horario transcrito de una imagen del portal)"
AVISO_PRIVACIDAD = (
    "Hola, soy TransportPublic, un servicio de información del Metropolitano en el Terminal Naranjal "
    "(proyecto académico en piloto). Te digo si un servicio está operando según el horario oficial de la ATU "
    "y qué alternativas hay; no doy horas de llegada. No guardamos tu número: solo un código irreversible derivado de él, "
    "tus consultas y las respuestas, hasta el fin del piloto, para medir si el servicio funciona. "
    "No se usan para perfilarte ni para entrenar modelos. Si no estás de acuerdo, no sigas escribiendo."
)
CIERRE = "Tú decides."
ERROR_SEGURO = "Disculpa, no pude responder eso ahora. Inténtalo de nuevo en un momento."
