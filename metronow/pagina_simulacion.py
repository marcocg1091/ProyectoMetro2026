"""Página /simulacion: buses animados sobre la ruta real. SIMULACIÓN ILUSTRATIVA, no dato en vivo."""

PAGINA_SIMULACION = r"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MetroNow · Simulación ilustrativa</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f4f5f2;color:#1d2321}
.aviso{background:#b3261e;color:#fff;padding:10px 16px;font-size:15px;text-align:center}
.aviso b{font-size:17px;letter-spacing:.5px}
header{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;padding:10px 16px;background:#075e54;color:#fff}
header h1{font-size:18px;margin:0}header a{color:#cfe;font-size:13px}
.ctl{display:flex;gap:8px;align-items:center;flex-wrap:wrap;font-size:14px}
.ctl select,.ctl input,.ctl button{font-size:14px;padding:4px 8px;border-radius:6px;border:1px solid #9bb}
.ctl button{background:#fff;cursor:pointer}
#reloj{font-size:26px;font-weight:700;font-variant-numeric:tabular-nums;margin-left:auto}
main{display:grid;grid-template-columns:minmax(300px,1fr) 400px;gap:12px;padding:12px;height:calc(100dvh - 120px)}
@media(max-width:860px){main{grid-template-columns:1fr;height:auto}#mapa{height:70vh}}
#mapa{background:#fff;border-radius:10px;box-shadow:0 1px 3px #0002;width:100%;height:100%}
aside{overflow:auto;display:flex;flex-direction:column;gap:12px}
.card{background:#fff;border-radius:10px;box-shadow:0 1px 3px #0002;padding:12px 14px}
.card h2{font-size:15px;margin:0 0 8px}
.lleg{display:flex;justify-content:space-between;align-items:center;padding:6px 0;border-bottom:1px solid #eee;font-size:15px}
.min{font-weight:700;font-size:18px;font-variant-numeric:tabular-nums}
.tag{font-size:12px;padding:2px 8px;border-radius:10px;color:#fff;margin-left:6px}
.ok{background:#1e8e3e}.lleno{background:#e8710a}.fs{background:#80868b}
table{width:100%;border-collapse:collapse;font-size:13px}td,th{padding:3px 4px;border-bottom:1px solid #eee;text-align:left}td.n{text-align:right;font-variant-numeric:tabular-nums}
.ley span{display:inline-flex;align-items:center;gap:4px;margin-right:12px;font-size:13px}.pt{width:12px;height:12px;border-radius:50%;display:inline-block}
.sup{font-size:12px;color:#444;line-height:1.45}
svg text{font-size:11px;fill:#333;paint-order:stroke;stroke:#fff;stroke-width:3px}
.est{cursor:pointer}.est.sel circle{stroke:#075e54;stroke-width:4}
</style></head><body>
<div class="aviso"><b>SIMULACIÓN ILUSTRATIVA</b> · No son datos en vivo. Así funcionaría MetroNow si la ATU publicara el GPS de los buses.</div>
<header><h1>MetroNow · buses sobre la ruta real</h1>
<div class="ctl"><label>Servicio <select id="srv"></select></label>
<label>Hora <input type="time" id="hini" value="06:30"></label>
<label>Velocidad <select id="vel"><option value="10">×10</option><option value="30" selected>×30</option><option value="60">×60</option></select></label>
<button id="play">⏸ Pausa</button></div>
<div id="reloj">06:30</div><a href="/">← volver al chat (sin minutos inventados)</a></header>
<main><svg id="mapa"></svg><aside>
<div class="card"><h2 id="tit">Próximos buses (simulado)</h2><div id="lista"></div>
<div class="sup" style="margin-top:6px">Toca una estación en el mapa para ver sus llegadas simuladas.</div></div>
<div class="card ley"><span><i class="pt ok"></i>Operando</span><span><i class="pt lleno"></i>Lleno</span><span><i class="pt fs"></i>Fuera de servicio</span></div>
<div class="card"><h2>Tiempo entre estaciones (simulado)</h2><table id="tramos"></table></div>
<div class="card sup" id="supuestos"></div>
</aside></main>
<script>
const $=id=>document.getElementById(id), NS='http://www.w3.org/2000/svg';
let D=null, simT=0, corriendo=true, ultimo=performance.now(), sel=0, arr=[], dep=[];
const hash=s=>{let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return ((h>>>0)%100000)/100000};
const hhmm=s=>{s=Math.floor(s);const h=Math.floor(s/3600)%24,m=Math.floor(s%3600/60);return String(h).padStart(2,'0')+':'+String(m).padStart(2,'0')};
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);(p||$('mapa')).appendChild(e);return e}

async function cargarServicios(){const l=await (await fetch('/api/simulacion/servicios')).json();
 $('srv').innerHTML=l.map(x=>`<option value="${x.trip_id}">${x.servicio} → ${x.destino}</option>`).join('');
 $('srv').value='A_0_LV'; await cargar()}
async function cargar(){D=await (await fetch('/api/simulacion?trip='+encodeURIComponent($('srv').value))).json();
 const v=D.supuestos.velocidad_kmh/3.6, det=D.supuestos.detencion_s; arr=[0];dep=[0];
 for(let i=1;i<D.estaciones.length;i++){arr[i]=dep[i-1]+(D.estaciones[i].dist-D.estaciones[i-1].dist)/v;dep[i]=arr[i]+det}
 sel=Math.max(0,D.estaciones.findIndex(e=>e.id==='MET:INDEPENDENCIA:NARANJAL'));
 const [h,m]=$('hini').value.split(':').map(Number); simT=h*3600+m*60; dibujarMapa(); tablaTramos(); supuestos()}

let proy;
function dibujarMapa(){const svg=$('mapa');svg.innerHTML='';const W=svg.clientWidth||600,H=svg.clientHeight||700;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
 const pts=D.trazado, k=Math.cos(pts[0][0]*Math.PI/180);
 let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const [la,lo] of pts){const x=lo*k,y=-la;x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}
 const pad=60,s=Math.min((W-2*pad-120)/(x1-x0||1e-9),(H-2*pad)/(y1-y0||1e-9)),ox=(W-(x1-x0)*s)/2,oy=(H-(y1-y0)*s)/2;
 proy=(la,lo)=>[ox+(lo*k-x0)*s,oy+(-la-y0)*s];
 el('polyline',{points:pts.map(p=>proy(p[0],p[1]).join(',')).join(' '),fill:'none',stroke:'#0b57d0',"stroke-width":6,"stroke-linecap":"round",opacity:.35});
 D.estaciones.forEach((e,i)=>{const [x,y]=proy(e.lat,e.lon),g=el('g',{class:'est'+(i===sel?' sel':''),'data-i':i});
  el('circle',{cx:x,cy:y,r:6,fill:'#fff',stroke:'#0b57d0','stroke-width':2.5},g);
  const t=el('text',{x:x+(i%2?-10:10),y:y+4,'text-anchor':i%2?'end':'start'},g);t.textContent=e.nombre;
  g.onclick=()=>{sel=i;dibujarMapa()}});
 el('g',{id:'buses'})}

function posEnTrazado(d){const p=D.trazado;let a=0,b=p.length-1;while(b-a>1){const m=(a+b)>>1;if(p[m][2]<=d)a=m;else b=m}
 const f=p[b][2]>p[a][2]?(d-p[a][2])/(p[b][2]-p[a][2]):0;return [p[a][0]+(p[b][0]-p[a][0])*f,p[a][1]+(p[b][1]-p[a][1])*f]}
function salidas(){const out=[];for(const w of D.salidas)for(let t=w.desde;t<w.hasta;t+=w.intervalo)out.push(t);return out}
function estado(t0){const h=hash(D.trip_id+t0),h2=hash('ll'+D.trip_id+t0),hora=t0%86400,punta=hora>=6.5*3600&&hora<=8.5*3600;
 if(h<D.supuestos.prob_fuera_servicio)return {fs:true};
 const pLleno=punta?.55:.15; return {fs:false,llenoDesde:h2<pLleno?Math.floor(hash('st'+t0)*Math.min(5,D.estaciones.length-1)):99}}
function distBus(t0,t){const r=t-t0,E=D.estaciones,n=E.length;if(r<0||r>arr[n-1])return null;
 for(let i=0;i<n;i++){if(r<=arr[i]){const f=(r-dep[i-1])/(arr[i]-dep[i-1]);return {d:E[i-1].dist+(E[i].dist-E[i-1].dist)*f,i:i-1}}
  if(r<=dep[i])return {d:E[i].dist,i}}return null}

function tick(){const ahora=performance.now();if(corriendo)simT+=(ahora-ultimo)/1000*Number($('vel').value);ultimo=ahora;
 if(D&&proy){$('reloj').textContent=hhmm(simT);const g=$('buses');g.innerHTML='';const lista=[];
  for(const t0 of salidas()){const st=estado(t0),b=distBus(t0,simT);
   if(b){const [la,lo]=posEnTrazado(b.d),[x,y]=proy(la,lo),lleno=!st.fs&&b.i>=st.llenoDesde;
    const c=st.fs?'#80868b':lleno?'#e8710a':'#1e8e3e';el('rect',{x:x-13,y:y-9,width:26,height:18,rx:5,fill:c,stroke:'#fff','stroke-width':2},g);
    const tx=el('text',{x:x,y:y+4,'text-anchor':'middle',style:'fill:#fff;stroke:none;font-weight:700;font-size:10px'},g);tx.textContent=D.servicio}
   const llega=t0+arr[sel];if(llega>=simT&&llega-simT<45*60)lista.push({llega,st,lleno:!st.fs&&sel>=st.llenoDesde})}
  lista.sort((a,b)=>a.llega-b.llega);$('tit').textContent=`Próximos ${D.servicio} en ${D.estaciones[sel].nombre} (simulado)`;
  $('lista').innerHTML=lista.slice(0,5).map(x=>{const m=Math.max(0,Math.round((x.llega-simT)/60));
   const tag=x.st.fs?'<span class="tag fs">fuera de servicio</span>':x.lleno?'<span class="tag lleno">llegaría lleno</span>':'<span class="tag ok">operando</span>';
   return `<div class="lleg"><span>${D.servicio} → ${D.destino}${tag}</span><span class="min">${m===0?'llegando':m+' min'}</span></div>`}).join('')||'<div class="sup">Sin buses simulados en los próximos 45 min a esta hora.</div>'}
 requestAnimationFrame(tick)}

function tablaTramos(){const E=D.estaciones,v=D.supuestos.velocidad_kmh/3.6;let h='<tr><th>Tramo</th><th class="n">m</th><th class="n">min</th></tr>',tot=0;
 for(let i=1;i<E.length;i++){const dm=E[i].dist-E[i-1].dist,s=dm/v+D.supuestos.detencion_s;tot+=s;h+=`<tr><td>${E[i-1].nombre} → ${E[i].nombre}</td><td class="n">${Math.round(dm)}</td><td class="n">${(s/60).toFixed(1)}</td></tr>`}
 h+=`<tr><th>Recorrido completo</th><th class="n">${Math.round(E[E.length-1].dist-E[0].dist)}</th><th class="n">${Math.round(tot/60)}</th></tr>`;$('tramos').innerHTML=h}
function supuestos(){const s=D.supuestos;$('supuestos').innerHTML=`<b>Qué es real y qué es supuesto</b><br>
 <b>Real:</b> trazado de la ruta, estaciones, distancias e intervalo entre salidas. ${D.fuente}<br>
 <b>Supuesto (no medido):</b> velocidad media de ${s.velocidad_kmh} km/h entre estaciones, ${s.detencion_s} s detenido en cada estación, buses llenos (más probable de 6:30 a 8:30) y ${Math.round(s.prob_fuera_servicio*100)} % de buses fuera de servicio, todo generado al azar con semilla fija.<br>
 Con GPS real de la ATU, estos supuestos se reemplazan por posiciones medidas, y MetroNow solo mostraría minutos si su error mediano es de 5 min o menos.`}

$('srv').onchange=cargar;$('hini').onchange=()=>{const [h,m]=$('hini').value.split(':').map(Number);simT=h*3600+m*60};
$('play').onclick=()=>{corriendo=!corriendo;$('play').textContent=corriendo?'⏸ Pausa':'▶ Seguir'};
window.onresize=()=>D&&dibujarMapa();cargarServicios();requestAnimationFrame(tick);
</script></body></html>"""
