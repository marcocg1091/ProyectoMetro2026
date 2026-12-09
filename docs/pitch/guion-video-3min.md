# Guion del video · TransportPublic (3 min) · versión 1

Narración en primera persona, tono de conversación: alguien que viaja en el Metropolitano y cuenta lo que vive. Unas 410 palabras, a ritmo calmado (unas 2,3 palabras por segundo). Cada cifra lleva su fuente en la columna derecha; en pantalla aparece abreviada.

| # | Tiempo | Voz en off | En pantalla | Fuente |
|---|---|---|---|---|
| 1 · Gancho | 0:00-0:20 | "Son las siete de la mañana. Estoy en el Terminal Naranjal, con la tarjeta en la mano, mirando el carril vacío. El expreso no llega. Y me hago la misma pregunta de todos los días: ¿espero… o me voy en una combi?" | Andén de madrugada, gente esperando, reloj que avanza | — |
| 2 · El problema | 0:20-0:50 | "No es solo una sensación. En las mediciones que la propia ATU publicó este año, hubo esperas de hasta treinta y un minutos en los expresos que salen de Naranjal. Treinta y un minutos parado, sin saber si el bus viene en uno o en veinte. Y lo peor no es esperar: es esperar a ciegas." | Contador que sube hasta 31 min | Mediciones de la ATU publicadas por RPP, 26-jun-2026 (2 mediciones en 2026) |
| 3 · Lo que dicen los pasajeros | 0:50-1:30 | "Con la Escuela de Gobierno de la PUCP le preguntamos a veintiocho pasajeros cómo viven esa espera. Tres de cada cuatro nos dijeron que las pantallas de la estación son poco o nada claras. Seis de cada diez ven las colas sobrecargadas en hora punta. Casi la mitad no siente rabia: siente resignación. Y casi uno de cada dos, la última vez que su bus demoró, se fue al transporte informal. Es una muestra pequeña, sí. Pero dice algo claro: cuando no hay información, la gente se rinde o se va." | Cuatro cifras grandes, una tras otra: 75 %, 64 %, 46 %, casi 1 de 2. Nota al pie: "Encuesta PUCP, n = 28" | Encuesta PUCP: 21 de 28, 18 de 28, 13 de 28, 13 de 28 (`docs/investigacion/02-sintesis-investigacion-pucp.md`, sección 3) |
| 4 · Por qué pasa | 1:30-1:50 | "¿Y por qué nadie te dice cuándo llega tu bus? Porque hoy no existe un dato abierto de llegadas del Metropolitano. Las apps que te dan minutos… los están adivinando." | Celular con "llega en 4 min" que se tacha | Deep research de validación (`docs/investigacion/deep-research/01-validacion.md`) |
| 5 · La solución | 1:50-2:20 | "Por eso hicimos TransportPublic. Le escribes por WhatsApp, como le escribirías a un amigo: '¿pasa el B?'. Y te responde con lo que sí se sabe: si tu servicio está operando según el horario oficial de la ATU, qué otros servicios salen ahora de tu estación, y si te conviene esperar. Y cuando no sabe algo, te lo dice. Nunca te inventa una hora de llegada." | Chat tipo WhatsApp con la pregunta y la respuesta | PRD, sección 1 |
| 6 · Beneficios | 2:20-2:40 | "No tienes que instalar nada. Cada respuesta trae su fuente y la fecha del dato. Y en mil doscientas sesenta y cuatro respuestas de prueba, no inventó ni un solo minuto. Para ti significa algo simple: decidir con información, no con ansiedad." | Tres íconos: sin instalar · con fuente · 0 minutos inventados | Prueba de barrera, `tests/test_barrera.py` (0 de 1 264) |
| 7 · La app | 2:40-3:00 | "Ya está funcionando. Esta es TransportPublic, en el Terminal Naranjal. Pruébala, y ayúdanos a que esperar el Metropolitano deje de ser una apuesta." | Grabación real de la app (las preguntas "¿pasa el B?" y "¿en cuánto llega el SXN?") + URL `proyecto-metro2026.vercel.app` | App desplegada en Vercel, 9-dic-2026 |

## Lo que no se dice (para no inventar)

- No se dice que haya usuarios reales: la prueba de campo no se ha hecho.
- No se usan las cifras viejas (90 % de frustración, 63 % de ansiedad, 85 % usaría la app).
- El 46 % de "casi 1 de cada 2" se calcula sobre 28 personas (13 de 28).
