// METRONOW · Demo Day. Cada cuadro es función pura de t (score.js manda).
(function () {
  const U = globalThis.U, S = globalThis.SCORE, Studio = globalThis.Studio, Subs = globalThis.Subs, R = globalThis.RUTA;
  const { clamp } = U;
  const W = 1920, H = 1080;
  const ev = S.ev;
  let VO = null, SUBS = [];

  // ---------- utilidades ----------
  const oc = (x) => 1 - Math.pow(1 - clamp(x), 3); // easeOutCubic
  const ob = (x) => { x = clamp(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }; // easeOutBack
  const ap = (t, t0, d = 0.6) => oc((t - t0) / d);
  const FONT = '"Segoe UI", "Inter", system-ui, sans-serif';
  const C = { bg1: '#0a1428', bg2: '#0f2a5c', cyan: '#22d3ee', blue: '#3b82f6', green: '#22c55e', orange: '#f97316', red: '#ef4444', amber: '#f59e0b', white: '#f8fafc', sub: '#94a3b8', card: 'rgba(255,255,255,0.06)', line: 'rgba(255,255,255,0.12)' };

  function txt(ctx, s, x, y, o = {}) {
    ctx.save();
    ctx.globalAlpha *= o.alpha ?? 1;
    ctx.font = `${o.weight || 700} ${o.size || 48}px ${FONT}`;
    ctx.fillStyle = o.color || C.white;
    ctx.textAlign = o.align || 'left';
    ctx.textBaseline = o.base || 'alphabetic';
    if (o.glow) { ctx.shadowColor = o.glow; ctx.shadowBlur = o.glowBlur || 30; }
    ctx.fillText(s, x, y);
    ctx.restore();
  }
  function wrap(ctx, s, x, y, maxW, o = {}) {
    ctx.save(); ctx.font = `${o.weight || 600} ${o.size || 40}px ${FONT}`;
    const words = s.split(' '); let line = '', lines = [];
    for (const w of words) { const test = line ? line + ' ' + w : w; if (ctx.measureText(test).width > maxW && line) { lines.push(line); line = w; } else line = test; }
    lines.push(line); ctx.restore();
    lines.forEach((l, i) => txt(ctx, l, x, y + i * (o.lh || (o.size || 40) * 1.3), o));
    return lines.length;
  }
  function rr(ctx, x, y, w, h, r, fill, stroke, lw = 2) {
    ctx.beginPath(); ctx.roundRect(x, y, w, h, r);
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); }
  }
  function fondo(ctx, t, tono = 0) {
    const g = ctx.createLinearGradient(0, 0, W, H);
    g.addColorStop(0, C.bg1); g.addColorStop(1, tono ? '#1a1240' : C.bg2);
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    // luces suaves que se mueven
    for (let i = 0; i < 3; i++) {
      const x = W * (0.2 + 0.3 * i) + Math.sin(t * 0.15 + i * 2) * 120, y = H * (0.3 + 0.2 * (i % 2)) + Math.cos(t * 0.12 + i) * 80;
      const rg = ctx.createRadialGradient(x, y, 0, x, y, 520);
      rg.addColorStop(0, i === 1 ? 'rgba(34,211,238,0.10)' : 'rgba(59,130,246,0.12)'); rg.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = rg; ctx.fillRect(0, 0, W, H);
    }
    // grilla tenue
    ctx.strokeStyle = 'rgba(255,255,255,0.035)'; ctx.lineWidth = 1;
    for (let x = (t * 6) % 80; x < W; x += 80) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
    for (let y = 0; y < H; y += 80) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
  }
  function etiqueta(ctx, s, x, y, color = C.cyan, alpha = 1) {
    ctx.save(); ctx.globalAlpha *= alpha; ctx.font = `700 26px ${FONT}`;
    const w = ctx.measureText(s).width + 36;
    rr(ctx, x, y, w, 46, 23, 'rgba(34,211,238,0.10)', color, 2);
    txt(ctx, s, x + 18, y + 32, { size: 26, color });
    ctx.restore();
  }
  function fuente(ctx, s, alpha = 1) { txt(ctx, 'Fuente: ' + s, W - 90, 118, { size: 22, weight: 500, color: C.sub, alpha, align: 'right' }); }
  function persona(ctx, x, y, s, color, alpha = 1) {
    ctx.save(); ctx.globalAlpha *= alpha; ctx.fillStyle = color;
    ctx.beginPath(); ctx.arc(x, y - 30 * s, 13 * s, 0, 7); ctx.fill();
    ctx.beginPath(); ctx.roundRect(x - 17 * s, y - 13 * s, 34 * s, 40 * s, 12 * s); ctx.fill();
    ctx.restore();
  }
  function bus(ctx, x, y, s, color, label, ang = 0) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s);
    ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 12;
    rr(ctx, -34, -18, 68, 36, 10, color); ctx.shadowBlur = 0;
    rr(ctx, -26, -11, 22, 12, 3, 'rgba(255,255,255,0.85)'); rr(ctx, 2, -11, 22, 12, 3, 'rgba(255,255,255,0.85)');
    if (label) txt(ctx, label, 0, 15, { size: 13, align: 'center', color: '#fff', weight: 800 });
    ctx.restore();
  }
  function telefono(ctx, x, y, w, h, alpha = 1) {
    ctx.save(); ctx.globalAlpha *= alpha;
    ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 60;
    rr(ctx, x, y, w, h, 56, '#0b0f19'); ctx.shadowBlur = 0;
    rr(ctx, x + 14, y + 14, w - 28, h - 28, 44, '#f5f8fc');
    rr(ctx, x + w / 2 - 70, y + 26, 140, 30, 15, '#0b0f19');
    ctx.restore();
  }

  // ---------- 1. gancho ----------
  function gancho(ctx, t) {
    fondo(ctx, t);
    // andén
    ctx.fillStyle = 'rgba(255,255,255,0.05)'; ctx.fillRect(0, 760, W, 320);
    ctx.fillStyle = C.amber; ctx.fillRect(0, 756, W, 8);
    for (let i = 0; i < 24; i++) { ctx.fillStyle = 'rgba(255,255,255,0.25)'; ctx.fillRect(((i * 160 - t * 40) % (W + 160)) - 80, 930, 90, 10); }
    for (let i = 0; i < 14; i++) persona(ctx, 140 + i * 125 + (i % 3) * 18, 745 + Math.sin(t * 1.5 + i) * 2, 1.6 + (i % 2) * 0.2, i % 4 === 0 ? '#334155' : '#1e293b', ap(t, 0.3 + i * 0.08));
    etiqueta(ctx, 'TERMINAL NARANJAL · METROPOLITANO', 90, 90, C.cyan, ap(t, 0.2));
    // reloj digital
    const min = Math.min(20, Math.floor(clamp((t - 2) / 16) * 20));
    const hh = `07:${String(min).padStart(2, '0')}`;
    rr(ctx, 1300, 170, 520, 220, 28, 'rgba(0,0,0,0.45)', C.line);
    txt(ctx, hh, 1560, 330, { size: 150, align: 'center', color: min >= 15 ? C.orange : C.cyan, glow: min >= 15 ? C.orange : C.cyan, glowBlur: 40, weight: 800 });
    txt(ctx, 'esperando el expreso', 1560, 370, { size: 26, align: 'center', color: C.sub, weight: 500 });
    // pregunta
    const k = ap(t, 11.5, 0.8);
    if (k > 0) {
      txt(ctx, '¿Espero…', 90, 420, { size: 110, weight: 800, alpha: k });
      const k2 = ap(t, 14.5, 0.8);
      txt(ctx, '…o me voy en combi?', 90, 545, { size: 110, weight: 800, color: C.orange, alpha: k2, glow: 'rgba(249,115,22,0.5)' });
    } else {
      txt(ctx, 'Son las 7 de la mañana.', 90, 470, { size: 84, weight: 800, alpha: ap(t, 1) });
      txt(ctx, 'El carril está vacío.', 90, 570, { size: 64, weight: 600, color: C.sub, alpha: ap(t, 4) });
    }
  }

  // ---------- 2. problema ----------
  function problema(ctx, t) {
    fondo(ctx, t);
    const t0 = S.S.problema[0];
    etiqueta(ctx, 'EL PROBLEMA', 90, 90, C.orange, ap(t, t0 + 0.2));
    const k = clamp((t - ev.contador) / 6);
    const n = Math.round(oc(k) * 31);
    // anillo
    const cx = 560, cy = 540, r = 300;
    ctx.lineWidth = 34; ctx.lineCap = 'round';
    ctx.strokeStyle = 'rgba(255,255,255,0.08)'; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
    const grad = ctx.createLinearGradient(cx - r, cy, cx + r, cy); grad.addColorStop(0, C.amber); grad.addColorStop(1, C.red);
    ctx.strokeStyle = grad; ctx.beginPath(); ctx.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (n / 31) * 0.86); ctx.stroke();
    txt(ctx, String(n), cx, cy + 70, { size: 230, align: 'center', weight: 900, glow: 'rgba(239,68,68,0.5)', alpha: ap(t, t0 + 0.5) });
    txt(ctx, 'minutos', cx, cy + 140, { size: 44, align: 'center', color: C.sub, weight: 600, alpha: ap(t, t0 + 0.5) });
    txt(ctx, 'Esperas de hasta', 1000, 380, { size: 56, weight: 600, color: C.sub, alpha: ap(t, t0 + 1.5) });
    txt(ctx, '31 minutos', 1000, 480, { size: 110, weight: 900, color: C.red, alpha: ap(t, ev.contador + 5.5), glow: 'rgba(239,68,68,0.4)' });
    wrap(ctx, 'en los expresos que salen de Naranjal, según mediciones de la propia ATU.', 1000, 560, 800, { size: 38, weight: 500, alpha: ap(t, ev.contador + 6.5) });
    const k3 = ap(t, 34, 0.8);
    if (k3 > 0) {
      rr(ctx, 1000, 700, 760, 150, 24, 'rgba(239,68,68,0.10)', 'rgba(239,68,68,0.5)');
      txt(ctx, 'Lo peor no es esperar:', 1040, 760, { size: 40, weight: 600, alpha: k3 });
      txt(ctx, 'es esperar a ciegas.', 1040, 820, { size: 52, weight: 800, color: C.orange, alpha: ap(t, 41) });
      ['¿1 min?', '¿20 min?', '¿viene?'].forEach((q, i) => txt(ctx, q, 1060 + i * 230, 920 - Math.sin(t * 2 + i) * 10, { size: 34, color: C.sub, alpha: ap(t, 36 + i * 0.6) * 0.8 }));
    }
    fuente(ctx, 'mediciones de la ATU publicadas por RPP, 26-jun-2026 (2 mediciones en 2026).', ap(t, ev.contador + 6));
  }

  // ---------- 3. encuesta ----------
  const STATS = [
    { t: ev.stat1, big: '75 %', k: 21, label: 've las pantallas de la estación poco o nada claras', color: C.cyan },
    { t: ev.stat2, big: '64 %', k: 18, label: 've las colas sobrecargadas en hora punta', color: C.blue },
    { t: ev.stat3, big: '46 %', k: 13, label: 'no siente rabia: siente resignación', color: C.amber },
    { t: ev.stat4, big: '1 de 2', k: 13, label: 'se fue al transporte informal la última vez que su bus demoró', color: C.orange },
  ];
  function encuesta(ctx, t) {
    fondo(ctx, t, 1);
    const t0 = S.S.encuesta[0];
    etiqueta(ctx, 'LO QUE DICEN LOS PASAJEROS', 90, 90, C.cyan, ap(t, t0 + 0.2));
    txt(ctx, '28 pasajeros encuestados', 90, 210, { size: 64, weight: 800, alpha: ap(t, t0 + 0.6) });
    txt(ctx, 'Escuela de Gobierno · PUCP', 90, 262, { size: 32, weight: 500, color: C.sub, alpha: ap(t, t0 + 1) });
    const actual = STATS.filter((s) => t >= s.t).pop();
    // waffle 7x4
    for (let i = 0; i < 28; i++) {
      const cx = 150 + (i % 7) * 100, cy = 420 + Math.floor(i / 7) * 130;
      const on = actual && i < actual.k;
      const pop = actual ? ob((t - actual.t - i * 0.025) / 0.4) : 0;
      persona(ctx, cx, cy, 1.5 * (on ? 0.9 + 0.1 * pop : 0.9), on ? actual.color : 'rgba(255,255,255,0.14)', ap(t, t0 + 1 + i * 0.03));
    }
    if (actual) {
      const k = ob((t - actual.t) / 0.55);
      ctx.save(); ctx.translate(1000, 560); ctx.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k);
      txt(ctx, actual.big, 0, 0, { size: 220, weight: 900, color: actual.color, glow: actual.color, glowBlur: 50, alpha: clamp((t - actual.t) * 4) });
      ctx.restore();
      wrap(ctx, actual.label, 1000, 660, 820, { size: 44, weight: 600, alpha: ap(t, actual.t + 0.2) });
      txt(ctx, `${actual.k} de 28`, 1000, 820, { size: 32, weight: 600, color: C.sub, alpha: ap(t, actual.t + 0.4) });
    } else {
      wrap(ctx, '¿Cómo viven la espera en la estación?', 1000, 520, 800, { size: 56, weight: 700, color: C.sub, alpha: ap(t, t0 + 1.4) });
    }
    // miniaturas de las cifras ya dichas
    STATS.forEach((s, i) => {
      if (t < s.t) return;
      const a = ap(t, s.t, 0.4);
      rr(ctx, 1000 + i * 205, 870, 190, 80, 16, 'rgba(255,255,255,0.06)', s === actual ? s.color : C.line, 2);
      txt(ctx, s.big, 1095 + i * 205, 925, { size: 36, weight: 800, align: 'center', color: s.color, alpha: a });
    });
    if (t > 79.5) {
      const a = ap(t, 79.5);
      rr(ctx, 90, 960 - 70, 780, 64, 32, 'rgba(255,255,255,0.06)', C.line);
      txt(ctx, 'Muestra pequeña (n = 28), pero el mensaje es claro.', 120, 932, { size: 28, weight: 600, alpha: a });
    }
    fuente(ctx, 'encuesta a pasajeros, Escuela de Gobierno PUCP (n = 28).', ap(t, ev.stat1));
  }

  // ---------- 4. por qué ----------
  function porque(ctx, t) {
    fondo(ctx, t);
    const t0 = S.S.porque[0];
    etiqueta(ctx, '¿POR QUÉ PASA?', 90, 90, C.amber, ap(t, t0 + 0.2));
    wrap(ctx, 'Hoy no existe un dato abierto de llegadas del Metropolitano.', 90, 300, 860, { size: 70, weight: 800, lh: 90, alpha: ap(t, t0 + 0.8) });
    wrap(ctx, 'Las apps que te dan minutos… los están adivinando.', 90, 640, 820, { size: 46, weight: 600, color: C.orange, alpha: ap(t, 99.3) });
    const px = 1180, py = 140, pw = 460, ph = 820;
    telefono(ctx, px, py, pw, ph, ap(t, t0 + 0.4));
    txt(ctx, 'Próximo bus', px + pw / 2, py + 220, { size: 34, align: 'center', color: '#475569', weight: 600, alpha: ap(t, t0 + 1) });
    txt(ctx, '4 min', px + pw / 2, py + 380, { size: 150, align: 'center', color: '#0f172a', weight: 900, alpha: ap(t, t0 + 1.2) });
    bus(ctx, px + pw / 2, py + 520, 2.2, C.blue, 'EX', 0);
    const k = clamp((t - ev.tacha) / 0.35);
    if (k > 0) {
      ctx.strokeStyle = C.red; ctx.lineWidth = 16; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(px + 60, py + 300); ctx.lineTo(px + 60 + (pw - 120) * k, py + 300 + 120 * k); ctx.stroke();
      const s = t - ev.tacha < 0.15 ? 1.3 : 1 + 0.3 * Math.exp(-(t - ev.tacha) * 8);
      ctx.save(); ctx.translate(px + pw / 2, py + 680); ctx.rotate(-0.12); ctx.scale(s, s);
      rr(ctx, -180, -50, 360, 100, 14, null, C.red, 8);
      txt(ctx, 'ADIVINADO', 0, 22, { size: 60, align: 'center', color: C.red, weight: 900 });
      ctx.restore();
    }
  }

  // ---------- 5. solución ----------
  function burbuja(ctx, x, y, w, lineas, yo, a, size = 26) {
    if (a <= 0) return 0;
    ctx.save(); ctx.globalAlpha *= a; ctx.translate(0, (1 - a) * 20);
    const h = 30 + lineas.length * (size * 1.35);
    const bx = yo ? x + w - Math.min(w, 60 + Math.max(...lineas.map((l) => l.length)) * size * 0.52) : x;
    const bw = yo ? x + w - bx : w;
    if (yo) { const g = ctx.createLinearGradient(bx, y, bx + bw, y + h); g.addColorStop(0, C.blue); g.addColorStop(1, '#0ea5e9'); rr(ctx, bx, y, bw, h, 22, g); }
    else rr(ctx, bx, y, bw, h, 22, '#ffffff', '#e2e8f0', 2);
    lineas.forEach((l, i) => {
      const bold = l.startsWith('**');
      txt(ctx, l.replace(/\*\*/g, ''), bx + 22, y + 22 + size + i * size * 1.35 - 6, { size, weight: bold ? 800 : 500, color: yo ? '#fff' : l.startsWith('●') ? (l.includes('No sé') ? '#b45309' : '#dc2626') : '#0f172a' });
    });
    ctx.restore();
    return h;
  }
  function solucion(ctx, t) {
    fondo(ctx, t, 1);
    const t0 = S.S.solucion[0];
    etiqueta(ctx, 'LA SOLUCIÓN', 90, 90, C.green, ap(t, t0 + 0.2));
    const kl = ob((t - t0 - 0.3) / 0.7);
    ctx.save(); ctx.translate(90, 250); ctx.scale(kl, kl);
    txt(ctx, 'Transport', 0, 0, { size: 120, weight: 900 });
    ctx.font = `900 120px ${FONT}`; const mw = ctx.measureText('Transport').width;
    txt(ctx, 'Public', mw, 0, { size: 120, weight: 900, color: C.cyan, glow: C.cyan, glowBlur: 30 });
    ctx.restore();
    txt(ctx, 'Le escribes como a un amigo.', 90, 330, { size: 40, weight: 500, color: C.sub, alpha: ap(t, t0 + 1.5) });
    const items = ['¿Opera según el horario oficial?', '¿Qué alternativas salen ahora?', '¿Te conviene esperar?'];
    items.forEach((s, i) => {
      const a = ap(t, 116 + i * 3.6);
      rr(ctx, 90, 420 + i * 120, 820, 92, 20, 'rgba(34,197,94,0.08)', a > 0 ? 'rgba(34,197,94,0.45)' : C.line);
      ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = C.green; ctx.beginPath(); ctx.arc(140, 466 + i * 120, 22, 0, 7); ctx.fill(); ctx.restore();
      txt(ctx, '✓', 140, 476 + i * 120, { size: 30, align: 'center', color: '#052e16', weight: 900, alpha: a });
      txt(ctx, s, 185, 478 + i * 120, { size: 38, weight: 700, alpha: a });
    });
    const kn = ap(t, 128.6);
    if (kn > 0) {
      rr(ctx, 90, 800, 820, 110, 22, 'rgba(245,158,11,0.10)', 'rgba(245,158,11,0.6)');
      txt(ctx, 'Si no sabe, te lo dice.', 125, 848, { size: 38, weight: 800, color: C.amber, alpha: kn });
      txt(ctx, 'Nunca inventa una hora de llegada.', 125, 890, { size: 30, weight: 600, alpha: ap(t, 130.5) });
    }
    // teléfono con el chat
    const px = 1160, py = 70, pw = 560, ph = 940;
    telefono(ctx, px, py, pw, ph, ap(t, t0 + 0.6));
    const hx = px + 14, hw = pw - 28;
    ctx.save(); ctx.beginPath(); ctx.roundRect(hx, py + 14, hw, ph - 28, 44); ctx.clip();
    const g = ctx.createLinearGradient(hx, 0, hx + hw, 0); g.addColorStop(0, C.blue); g.addColorStop(1, '#06b6d4');
    ctx.fillStyle = g; ctx.fillRect(hx, py + 14, hw, 150);
    txt(ctx, 'TransportPublic', hx + 40, py + 110, { size: 36, weight: 800 });
    txt(ctx, '● Terminal Naranjal', hx + 40, py + 145, { size: 20, weight: 600, color: '#dcfce7' });
    const cx = hx + 26, cw = hw - 52;
    let y = py + 200;
    y += burbuja(ctx, cx, y, cw, ['¿pasa el B?'], true, ap(t, ev.pregunta, 0.35)) + 18;
    if (t > ev.pregunta + 0.6 && t < ev.respuesta) {
      [0, 1, 2].forEach((i) => { ctx.fillStyle = '#94a3b8'; ctx.globalAlpha = 0.4 + 0.6 * Math.abs(Math.sin(t * 6 + i)); ctx.beginPath(); ctx.arc(cx + 30 + i * 22, y + 30, 8, 0, 7); ctx.fill(); ctx.globalAlpha = 1; });
    }
    y += burbuja(ctx, cx, y, cw, ['● No opera ahora', 'Lo siento, el **B no está', '**operando** ahora: sale de', 'Chimpu Ocllo desde las 10:00.', 'Desde Naranjal **ahora operan:**', 'A, D, EX10 y SXN.', 'Fuente: portal de la ATU.'], false, ap(t, ev.respuesta, 0.4), 24) + 18;
    y += burbuja(ctx, cx, y, cw, ['¿en cuánto llega el SXN?'], true, ap(t, 127.8, 0.35)) + 18;
    burbuja(ctx, cx, y, cw, ['● No sé (y te lo digo)', 'No tengo la hora de llegada:', 'la ATU no publica la ubicación', 'de los buses. No te invento minutos.'], false, ap(t, 129.6, 0.4), 24);
    ctx.restore();
  }

  // ---------- 6. mapa ----------
  function mapa(ctx, t) {
    fondo(ctx, t);
    const t0 = S.S.mapa[0];
    etiqueta(ctx, 'LO QUE VIENE', 90, 90, C.cyan, ap(t, t0 + 0.2));
    txt(ctx, 'Cuando la ATU abra su GPS…', 90, 210, { size: 64, weight: 800, alpha: ap(t, t0 + 0.6) });
    txt(ctx, 'Ruta A · Naranjal → Estación Central · trazado real', 90, 262, { size: 30, weight: 500, color: C.sub, alpha: ap(t, t0 + 1) });
    // proyección
    const pts = R.trazado, k = Math.cos(pts[0][0] * Math.PI / 180);
    let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
    for (const [la, lo] of pts) { const x = lo * k, y = -la; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
    const bx = 760, by = 120, bw = 1060, bh = 880, s = Math.min(bw / (x1 - x0), bh / (y1 - y0)) * 0.9;
    const ox = bx + (bw - (x1 - x0) * s) / 2, oy = by + (bh - (y1 - y0) * s) / 2;
    const P = (la, lo) => [ox + (lo * k - x0) * s, oy + (-la - y0) * s];
    // "manzanas" de fondo
    ctx.save(); ctx.globalAlpha = 0.5 * ap(t, t0 + 0.5);
    for (let i = 0; i < 70; i++) { const rx = bx + U.hash(i, 1) * bw, ry = by + U.hash(i, 2) * bh; rr(ctx, rx, ry, 30 + U.hash(i, 3) * 60, 20 + U.hash(i, 4) * 40, 6, 'rgba(255,255,255,0.04)'); }
    ctx.restore();
    const prog = clamp((t - t0 - 0.8) / 4);
    const total = pts[pts.length - 1][2];
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.strokeStyle = 'rgba(59,130,246,0.25)'; ctx.lineWidth = 26; ctx.beginPath();
    pts.forEach((p, i) => { if (p[2] > total * prog) return; const [x, y] = P(p[0], p[1]); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }); ctx.stroke();
    ctx.strokeStyle = C.blue; ctx.lineWidth = 9; ctx.stroke();
    R.estaciones.forEach((e, i) => {
      if (e.d > total * prog + 1) return;
      const [x, y] = P(e.lat, e.lon), a = ap(t, t0 + 0.8 + 4 * e.d / total, 0.3);
      ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = '#fff'; ctx.strokeStyle = C.blue; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(x, y, 10, 0, 7); ctx.fill(); ctx.stroke(); ctx.restore();
      txt(ctx, e.n, x + (i % 2 ? -22 : 22), y + 8, { size: 22, weight: 600, align: i % 2 ? 'right' : 'left', alpha: a, color: '#e2e8f0' });
    });
    // buses en movimiento
    const pos = (d) => { let a = 0, b = pts.length - 1; while (b - a > 1) { const m = (a + b) >> 1; if (pts[m][2] <= d) a = m; else b = m; } const f = (d - pts[a][2]) / Math.max(1, pts[b][2] - pts[a][2]); return P(pts[a][0] + (pts[b][0] - pts[a][0]) * f, pts[a][1] + (pts[b][1] - pts[a][1]) * f); };
    if (prog >= 1) {
      for (let j = 0; j < 6; j++) {
        const d = ((t - t0 - 5) * 260 + j * total / 6) % total;
        const [x, y] = pos(d), lleno = j === 2 || j === 4;
        bus(ctx, x, y, 0.9, lleno ? C.orange : C.green, 'A', 0);
      }
      // tarjeta de próximo bus
      const a = ap(t, t0 + 6);
      rr(ctx, 90, 380, 560, 220, 26, 'rgba(255,255,255,0.07)', C.line);
      txt(ctx, 'Tu estación: Naranjal', 125, 440, { size: 30, weight: 600, color: C.sub, alpha: a });
      txt(ctx, 'Cada bus sobre la ruta,', 125, 505, { size: 40, weight: 800, alpha: a });
      txt(ctx, 'estación por estación.', 125, 560, { size: 40, weight: 800, color: C.cyan, alpha: a });
      const a2 = ap(t, t0 + 9);
      [['Con espacio', C.green], ['Lleno', C.orange], ['Fuera de servicio', '#94a3b8']].forEach(([l, c], i) => {
        ctx.save(); ctx.globalAlpha = a2; rr(ctx, 90, 650 + i * 70, 22, 22, 6, c); ctx.restore(); txt(ctx, l, 130, 670 + i * 70, { size: 30, weight: 600, alpha: a2 });
      });
    }
    txt(ctx, 'Vista futura: posiciones calculadas, no GPS en vivo.', 90, 300, { size: 22, weight: 500, color: C.sub, alpha: ap(t, t0 + 2) });
  }

  // ---------- 7. beneficios ----------
  function beneficios(ctx, t) {
    fondo(ctx, t, 1);
    const t0 = S.S.beneficios[0];
    etiqueta(ctx, 'POR QUÉ CREERNOS', 90, 90, C.green, ap(t, t0 + 0.2));
    const cards = [
      { t: ev.cards[0], big: '0', unit: 'apps que instalar', sub: 'funciona en el chat' },
      { t: ev.cards[1], big: '100 %', unit: 'respuestas con fuente', sub: 'y la fecha del dato' },
      { t: ev.cards[2], big: '0', unit: 'minutos inventados', sub: 'en 1 264 respuestas de prueba' },
    ];
    cards.forEach((c, i) => {
      const k = ob((t - c.t) / 0.6); if (k <= 0) return;
      const x = 90 + i * 590, y = 300;
      ctx.save(); ctx.translate(x + 270, y + 280); ctx.scale(k, k); ctx.translate(-x - 270, -y - 280);
      rr(ctx, x, y, 540, 560, 36, 'rgba(255,255,255,0.06)', i === 2 ? C.green : C.line, 3);
      txt(ctx, c.big, x + 270, y + 250, { size: 180, weight: 900, align: 'center', color: i === 2 ? C.green : C.cyan, glow: i === 2 ? C.green : C.cyan, glowBlur: 40 });
      txt(ctx, c.unit, x + 270, y + 360, { size: 40, weight: 800, align: 'center' });
      txt(ctx, c.sub, x + 270, y + 420, { size: 30, weight: 500, align: 'center', color: C.sub });
      ctx.restore();
    });
    fuente(ctx, 'prueba de barrera del verificador de cifras (tests/test_barrera.py), 9-dic-2026.', ap(t, ev.cards[2]));
  }

  // ---------- 8. cierre ----------
  function cierre(ctx, t) {
    fondo(ctx, t);
    const k = ob((t - ev.logo) / 0.7);
    ctx.save(); ctx.translate(960, 420); ctx.scale(k, k);
    rr(ctx, -70, -190, 140, 140, 36, null, null);
    const g = ctx.createLinearGradient(-70, -190, 70, -50); g.addColorStop(0, C.blue); g.addColorStop(1, '#06b6d4');
    rr(ctx, -70, -190, 140, 140, 36, g);
    bus(ctx, 0, -120, 1.3, 'rgba(255,255,255,0.0)', '', 0);
    txt(ctx, '🚌', 0, -95, { size: 80, align: 'center' });
    ctx.font = `900 150px ${FONT}`; const w1 = ctx.measureText('Transport').width, w2 = ctx.measureText('Public').width;
    txt(ctx, 'Transport', -(w1 + w2) / 2, 80, { size: 150, weight: 900 });
    txt(ctx, 'Public', -(w1 + w2) / 2 + w1, 80, { size: 150, weight: 900, color: C.cyan, glow: C.cyan, glowBlur: 40 });
    ctx.restore();
    txt(ctx, 'Decide si esperas tu bus con datos, no con ansiedad.', 960, 590, { size: 44, weight: 600, align: 'center', alpha: ap(t, ev.logo + 0.8) });
    const a = ap(t, ev.logo + 1.6);
    ctx.save(); ctx.globalAlpha = a; ctx.font = `800 46px ${FONT}`; const uw = ctx.measureText('proyecto-metro2026.vercel.app').width + 80; ctx.restore();
    rr(ctx, 960 - uw / 2, 660, uw, 90, 45, `rgba(34,211,238,${0.12 * a})`, `rgba(34,211,238,${a})`, 3);
    txt(ctx, 'proyecto-metro2026.vercel.app', 960, 720, { size: 46, weight: 800, align: 'center', color: C.cyan, alpha: a });
    txt(ctx, 'AI for Developers · 30X · Demo Day 2026', 960, 860, { size: 28, weight: 500, align: 'center', color: C.sub, alpha: ap(t, ev.logo + 2.4) });
  }

  const ESCENAS = { gancho, problema, encuesta, porque, solucion, mapa, beneficios, cierre };
  const seccion = (t) => Object.entries(S.S).find(([, [a, b]]) => t >= a && t < b) || ['cierre', S.S.cierre];

  Studio.film({
    fadeOut: 1.2,
    async init() { VO = await Studio.loadJSON('out/voice.json'); SUBS = Subs.fromVoice(VO, { maxWords: 9 }); },
    draw(ctx, t) {
      const [nombre, [a]] = seccion(t);
      ESCENAS[nombre](ctx, t);
      // transición: barrido de luz al entrar a cada escena
      const d = t - a;
      if (a > 0 && d < 0.45) { ctx.fillStyle = `rgba(10,20,40,${1 - d / 0.45})`; ctx.fillRect(0, 0, W, H); }
      if (SUBS.length) Subs.draw(ctx, t, SUBS, { style: 'box', size: 38 });
    },
  });
})();
