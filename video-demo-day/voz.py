"""Voz en off con edge-tts (voz neuronal peruana). Genera out/voz.wav y out/voice.json con tiempos reales por palabra.

Uso:  python voz.py [es-PE-CamilaNeural|es-PE-AlexNeural] [velocidad, ej. -4%]
Las líneas y sus tiempos de inicio vienen de score.js (una sola fuente de verdad).
"""
import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

VOZ = sys.argv[1] if len(sys.argv) > 1 else "es-PE-CamilaNeural"
VEL = sys.argv[2] if len(sys.argv) > 2 else "-4%"
OUT = Path("out")
(OUT / "voz").mkdir(parents=True, exist_ok=True)
lineas = json.loads(subprocess.check_output(["node", "-e", "console.log(JSON.stringify(require('./score').vo))"], text=True))
DUR = float(subprocess.check_output(["node", "-e", "console.log(require('./score').DURATION)"], text=True))


async def una(i, l):
    com = edge_tts.Communicate(l["text"], VOZ, rate=VEL, boundary="WordBoundary")
    audio, palabras = bytearray(), []
    async for c in com.stream():
        if c["type"] == "audio":
            audio += c["data"]
        elif c["type"] == "WordBoundary":
            t = c["offset"] / 1e7
            palabras.append({"w": c["text"], "t": round(l["at"] + t, 3), "end": round(l["at"] + t + c["duration"] / 1e7, 3)})
    f = OUT / "voz" / f"l{i:02d}.mp3"
    f.write_bytes(audio)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], text=True))
    return f, dur, palabras


async def main():
    res = [await una(i, l) for i, l in enumerate(lineas)]
    salida, choques = [], []
    for i, (l, (f, dur, pal)) in enumerate(zip(lineas, res)):
        fin = l["at"] + dur
        sig = lineas[i + 1]["at"] if i + 1 < len(lineas) else DUR
        if fin > sig - 0.2:
            choques.append(f"línea {i} termina en {fin:.1f}s y la siguiente empieza en {sig:.1f}s")
        salida.append({"t": l["at"], "end": round(fin, 3), "text": l["text"], "who": l.get("who", "narrador"), "words": pal})
    (OUT / "voice.json").write_text(json.dumps({"engine": "edge-tts:" + VOZ, "lines": salida}, ensure_ascii=False), encoding="utf-8")
    # mezcla: cada línea en su instante
    entradas, filtros = [], []
    for i, (l, (f, _, _)) in enumerate(zip(lineas, res)):
        entradas += ["-i", str(f)]
        ms = int(l["at"] * 1000)
        filtros.append(f"[{i}:a]aresample=48000,adelay={ms}|{ms}[a{i}]")
    mezcla = ";".join(filtros) + ";" + "".join(f"[a{i}]" for i in range(len(res))) + f"amix=inputs={len(res)}:normalize=0,apad=whole_dur={DUR}[o]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex", mezcla, "-map", "[o]", "-ac", "2", "-t", str(DUR), str(OUT / "voz.wav")], check=True)
    print(f"out/voz.wav listo con {VOZ} ({VEL}).")
    print("\n".join(choques) if choques else "Sin choques entre líneas.")


asyncio.run(main())
