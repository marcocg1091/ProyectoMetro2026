// Banda sonora: cama lo-fi suave bajo la voz, un "pop" por cada cifra, un golpe en la tacha y un acorde final.
const path = require('path');
const { SR, Bus, reverb } = require('./engine/audio/dsp');
const I = require('./engine/audio/instruments');
const MIX = require('./engine/audio/mix');
const Genre = require('./engine/audio/genres');
const Voice = require('./engine/audio/voice');
const sc = require('./score');
const { T, DURATION, m, ev, clock, chordAt } = sc;

const N = Math.ceil(DURATION * SR);
const bus = () => new Bus(N);
const buses = { drums: bus(), bass: bus(), pad: bus(), keys: bus() };
const lead = bus(), fx = bus(), verb = bus();
const bars = Math.floor(DURATION / T(1));

Genre.play('lofi', { clock, from: 0, to: 7, chordAt, buses, drums: false, bassline: false, gain: 0.7 });
Genre.play('lofi', { clock, from: 7, to: bars, chordAt, buses, gain: 0.55 });
for (const k of ['stat1', 'stat2', 'stat3', 'stat4']) { const x = I.pluck(m('E5')); lead.addMono(x, ev[k], 0.3); verb.addMono(x, ev[k], 0.2); fx.addMono(I.pop(1600), ev[k], 0.25); }
fx.addMono(I.thud(70, 0.15), ev.tacha, 0.7);
fx.addMono(I.scratch ? I.scratch(0.25) : I.thud(120, 0.1), ev.tacha, 0.25);
for (const t of ev.cards) fx.addMono(I.pop(1900), t, 0.25);
for (const n of [m('C4'), m('E4'), m('G4'), m('C5')]) { const x = I.musicBox(n); lead.addMono(x, ev.logo, 0.18); verb.addMono(x, ev.logo, 0.25); }
fx.addMono(I.crash(3), ev.logo, 0.2);

// Voz neuronal de edge-tts (python voz.py) si existe; si no, el motor local o silencio con tiempos estimados.
const fs = require('fs');
const vozWav = path.join(__dirname, 'out', 'voz.wav');
const vo = fs.existsSync(vozWav)
  ? { bus: MIX.loadAudio(vozWav, { length: DURATION }), engine: 'edge-tts' }
  : Voice.speak(sc.vo, { out: path.join(__dirname, 'out'), length: DURATION });
const music = [buses.drums, buses.bass, buses.pad, buses.keys, lead];
MIX.duck(music, vo.bus, { depth: 0.6 });
const room = reverb(verb, { room: 0.7, damp: 0.4 });
const stems = { ...buses, lead, fx, voice: vo.bus, verb: room };
const GAIN = { drums: 0.6, bass: 0.7, pad: 0.9, keys: 0.8, lead: 0.9, fx: 0.9, voice: 1.8, verb: 0.4 };
const mix = MIX.mixdown(stems, GAIN, { stemDir: process.env.STEMS ? path.join(__dirname, 'out') : null });
MIX.highpass(mix, 28);
MIX.fadeOut(mix, DURATION - 2, DURATION);
const res = MIX.master(mix, 0.8, undefined, { lufs: process.env.LUFS ? +process.env.LUFS : -14 });
MIX.writeWav(path.join(__dirname, 'out', 'music.wav'), mix);
console.log(`out/music.wav  ${DURATION.toFixed(1)}s  ${res.lufs.toFixed(1)} LUFS  voice: ${vo.engine}`);
