// TRANSPORTPUBLIC · Demo Day (16:9, ~3 min). Línea de tiempo única: escenas, voz en off y subtítulos.
// Cada cifra lleva su fuente en pantalla (docs/pitch/guion-video-3min.md).
(function () {
  const node = typeof require !== 'undefined';
  const U = node ? require('./engine/util') : globalThis.U;
  const MU = node ? require('./engine/music') : globalThis.MUSIC;
  const { m, makeClock, makeChords } = MU;

  const FPS = 30;
  const FORMAT = '16:9';
  const STYLE = 'flat';
  const [W, H] = U.formatSize(FORMAT);
  const SAFE = U.safeArea(W, H);
  const clock = makeClock({ bpm: 90, offset: 0 }); // 1 compás = 2,667 s
  const { T, BEAT } = clock;

  // Escenas (segundos). La voz de cada escena empieza ~0,6 s después del corte.
  const S = {
    gancho: [0, 20], problema: [20, 47], encuesta: [47, 90], porque: [90, 107],
    solucion: [107, 137], mapa: [137, 157], beneficios: [157, 172], cierre: [172, 182],
  };
  const DURATION = 182;

  const vo = [
    { at: 1.2, text: 'Son las siete de la mañana. Estoy en el Terminal Naranjal, con la tarjeta en la mano, mirando el carril vacío.' },
    { at: 9.5, text: 'El expreso no llega. Y me hago la misma pregunta de todos los días: ¿espero… o me voy en una combi?' },
    { at: 20.6, text: 'No es solo una sensación. En las mediciones que la propia ATU publicó este año, hubo esperas de hasta treinta y un minutos en los expresos que salen de Naranjal.' },
    { at: 33.5, text: 'Treinta y un minutos parado, sin saber si el bus viene en uno o en veinte. Y lo peor no es esperar: es esperar a ciegas.' },
    { at: 47.6, text: 'Con la Escuela de Gobierno de la PUCP le preguntamos a veintiocho pasajeros cómo viven esa espera.' },
    { at: 54.5, text: 'Tres de cada cuatro nos dijeron que las pantallas de la estación son poco o nada claras.' },
    { at: 61.5, text: 'Seis de cada diez ven las colas sobrecargadas en hora punta.' },
    { at: 67.0, text: 'Casi la mitad no siente rabia: siente resignación.' },
    { at: 72.0, text: 'Y casi uno de cada dos, la última vez que su bus demoró, se fue al transporte informal.' },
    { at: 79.5, text: 'Es una muestra pequeña, sí. Pero dice algo claro: cuando no hay información, la gente se rinde… o se va.' },
    { at: 90.6, text: '¿Y por qué nadie te dice cuándo llega tu bus? Porque hoy no existe un dato abierto de llegadas del Metropolitano.' },
    { at: 99.5, text: 'Las apps que te dan minutos… los están adivinando.' },
    { at: 107.6, text: 'Por eso hicimos Transport Public. Le escribes como le escribirías a un amigo: ¿pasa el B?' },
    { at: 115.0, text: 'Y te responde con lo que sí se sabe: si tu servicio está operando según el horario oficial, qué otros servicios salen ahora de tu estación, y si te conviene esperar.' },
    { at: 128.5, text: 'Y cuando no sabe algo, te lo dice. Nunca te inventa una hora de llegada.' },
    { at: 137.6, text: 'Y estamos listos para lo que viene: el día que la ATU abra el GPS de sus buses, así verás cada bus sobre la ruta real, estación por estación.' },
    { at: 148.2, text: 'Con espacio, lleno o fuera de servicio: sabrás qué bus te conviene, sin adivinar.' },
    { at: 157.6, text: 'Sin instalar nada. Cada respuesta con su fuente y su fecha. Y en mil doscientas sesenta y cuatro respuestas de prueba, ni un solo minuto inventado.' },
    { at: 172.6, text: 'Transport Public ya está funcionando. Pruébalo, y ayúdanos a que esperar el Metropolitano deje de ser una apuesta.' },
  ].map((l) => ({ ...l, who: 'narrador' }));

  // Acordes suaves (Do mayor, I–V–vi–IV) bajo toda la pieza.
  const loop = ['C', 'G', 'Am', 'F'];
  const bars = Math.ceil(DURATION / T(1));
  const { chords, chordAt } = makeChords(clock, {
    C: { notes: ['E3', 'G3', 'C4'], bass: 'C2' }, G: { notes: ['D3', 'G3', 'B3'], bass: 'G1' },
    Am: { notes: ['E3', 'A3', 'C4'], bass: 'A1' }, F: { notes: ['F3', 'A3', 'C4'], bass: 'F1' },
  }, Array.from({ length: bars + 1 }, (_, b) => [b, 0, 4, loop[b % 4]]));

  // Momentos clave (el picture y el sonido leen lo mismo).
  const ev = {
    contador: 24.5, stat1: 54.5, stat2: 61.5, stat3: 67.0, stat4: 72.0,
    tacha: 100.0, pregunta: 109.5, respuesta: 113.5, mapa: 137.0, cards: [158.5, 162.5, 166.5], logo: 172.0,
  };
  const markers = {
    escena2: { t: S.problema[0], sync: 'v' }, escena3: { t: S.encuesta[0], sync: 'v' },
    stat1: { t: ev.stat1, sync: 'av' }, stat2: { t: ev.stat2, sync: 'av' }, stat3: { t: ev.stat3, sync: 'av' }, stat4: { t: ev.stat4, sync: 'av' },
    tacha: { t: ev.tacha, sync: 'av' }, mapa: { t: ev.mapa, sync: 'v' }, logo: { t: ev.logo, sync: 'av' },
  };

  const SCORE = { FPS, FORMAT, STYLE, W, H, SAFE, DURATION, clock, T, BEAT, S, m, chords, chordAt, vo, ev, markers };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
