"""Página del chat (/): interfaz moderna sobre la misma API /api/mensaje."""

SERVICIOS = ["A", "B", "C", "D", "EX2", "EX3", "EX10", "EX11", "SX", "SXN", "SXN-22A"]

PAGINA_CHAT = r"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#2563eb">
<title>TransportPublic · Terminal Naranjal</title>
<style>
:root{--bg:#f5f8fc;--card:#fff;--txt:#14213d;--sub:#5b6b82;--line:#e3e8ef;--pri:#2563eb;--pri2:#7c3aed;--ok:#16a34a;--no:#dc2626;--warn:#d97706;--yo:linear-gradient(135deg,#2563eb,#0ea5e9);--shadow:0 8px 30px rgba(20,33,61,.10)}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;height:100%;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--txt);background:var(--bg)}
body{display:flex;justify-content:center;background:radial-gradient(1200px 600px at 10% -10%,rgba(37,99,235,.18),transparent),radial-gradient(900px 500px at 110% 10%,rgba(124,58,237,.16),transparent),var(--bg)}
.wrap{display:flex;gap:28px;align-items:center;max-width:1100px;width:100%;padding:0}
.hero{flex:1;display:none;padding:40px}
.hero h1{font-size:44px;line-height:1.05;margin:0 0 14px;letter-spacing:-1px}
.hero h1 span{background:var(--yo);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{color:var(--sub);font-size:17px;line-height:1.5;max-width:440px}
.feat{display:grid;gap:10px;margin-top:22px}.feat div{display:flex;gap:10px;align-items:center;font-size:15px}
.feat i{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:var(--card);box-shadow:var(--shadow);font-style:normal}
.hero a.sim{display:inline-flex;margin-top:22px;padding:10px 16px;border-radius:12px;background:var(--card);color:var(--txt);text-decoration:none;box-shadow:var(--shadow);font-weight:600}
@media(min-width:980px){.hero{display:block}.app{height:min(860px,94dvh);border-radius:28px;margin:3dvh 0}}
.app{width:100%;max-width:440px;height:100dvh;display:flex;flex-direction:column;background:var(--bg);box-shadow:var(--shadow);overflow:hidden;position:relative}
header{background:linear-gradient(135deg,#2563eb,#0ea5e9 70%,#06b6d4);color:#fff;padding:14px 16px 16px}
.top{display:flex;align-items:center;gap:12px}
.logo{width:42px;height:42px;border-radius:14px;background:rgba(255,255,255,.14);display:grid;place-items:center;backdrop-filter:blur(6px)}
.tt b{font-size:18px;display:block}.tt small{font-size:12px;opacity:.85;display:flex;align-items:center;gap:6px}
.dot{width:8px;height:8px;border-radius:50%;background:#4ade80;box-shadow:0 0 0 0 rgba(74,222,128,.7);animation:pulse 2s infinite}
@keyframes pulse{70%{box-shadow:0 0 0 8px rgba(74,222,128,0)}100%{box-shadow:0 0 0 0 rgba(74,222,128,0)}}
.acts{margin-left:auto;display:flex;gap:6px}
.ib{width:38px;height:38px;border-radius:12px;border:0;background:rgba(255,255,255,.14);color:#fff;display:grid;place-items:center;cursor:pointer;text-decoration:none}
.ib:hover{background:rgba(255,255,255,.24)}
.hora{margin-top:12px;display:flex;align-items:center;gap:8px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18);border-radius:12px;padding:8px 12px;font-size:13px;cursor:pointer;width:100%;color:#fff;text-align:left}
.hora b{font-weight:600}.hora .chip{margin-left:auto;font-size:11px;padding:2px 8px;border-radius:999px;background:rgba(255,255,255,.9);color:#1d4ed8;font-weight:700}
.hora .chip.real{background:#4ade80;color:#052e16}
#chat{flex:1;overflow-y:auto;padding:16px 14px 8px;display:flex;flex-direction:column;gap:10px;scroll-behavior:smooth}
.fila{display:flex;gap:8px;align-items:flex-end;animation:entra .28s ease-out}
.fila.yo{justify-content:flex-end}
@keyframes entra{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.av{width:30px;height:30px;border-radius:10px;background:var(--yo);display:grid;place-items:center;flex:none}
.msg{max-width:82%;padding:10px 13px;border-radius:18px;line-height:1.42;font-size:15px;white-space:pre-wrap;word-wrap:break-word}
.bot .msg{background:var(--card);border-bottom-left-radius:6px;box-shadow:0 1px 2px rgba(0,0,0,.06)}
.yo .msg{background:var(--yo);color:#fff;border-bottom-right-radius:6px}
.badge{display:flex;width:fit-content;align-items:center;gap:6px;font-size:12px;font-weight:700;padding:3px 10px;border-radius:999px;margin-bottom:6px}
.b-ok{background:rgba(22,163,74,.14);color:var(--ok)}.b-no{background:rgba(220,38,38,.12);color:var(--no)}.b-warn{background:rgba(217,119,6,.14);color:var(--warn)}
.fuente{display:flex;gap:6px;align-items:center;margin-top:8px;padding-top:8px;border-top:1px dashed var(--line);font-size:12px;color:var(--sub)}
.priv{font-size:12px;color:var(--sub);background:var(--card);border:1px solid var(--line);border-radius:14px;padding:8px 12px;align-self:center;max-width:92%;text-align:center}
.priv summary{cursor:pointer;font-weight:600;list-style:none}
.typing .msg{display:flex;gap:4px;padding:14px}.typing span{width:7px;height:7px;border-radius:50%;background:var(--sub);animation:t 1.2s infinite}
.typing span:nth-child(2){animation-delay:.15s}.typing span:nth-child(3){animation-delay:.3s}
@keyframes t{0%,60%,100%{opacity:.25;transform:none}30%{opacity:1;transform:translateY(-3px)}}
.bien{background:var(--card);border-radius:22px;padding:18px;box-shadow:var(--shadow);animation:entra .3s}
.bien h2{margin:0 0 4px;font-size:20px}.bien p{margin:0 0 14px;color:var(--sub);font-size:14px}
.ints{display:grid;gap:10px}
.int{display:flex;align-items:center;gap:12px;border:1px solid var(--line);background:transparent;color:var(--txt);border-radius:16px;padding:12px;cursor:pointer;text-align:left;font-size:15px;transition:.15s}
.int:hover{border-color:var(--pri);transform:translateY(-1px)}
.int i{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;font-style:normal;font-size:20px;flex:none}
.int small{display:block;color:var(--sub);font-size:12px}
.srvs{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.srv{border:0;border-radius:12px;padding:9px 13px;font-weight:800;font-size:14px;color:#fff;cursor:pointer;min-width:48px;transition:.15s}
.srv:hover{transform:scale(1.06)}
.sug{display:flex;gap:8px;overflow-x:auto;padding:4px 14px 10px;scrollbar-width:none}.sug::-webkit-scrollbar{display:none}
.sug button{flex:none;border:1px solid var(--line);background:var(--card);color:var(--txt);border-radius:999px;padding:8px 13px;font-size:13px;cursor:pointer;white-space:nowrap}
.sug button:hover{border-color:var(--pri);color:var(--pri)}
form{display:flex;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:var(--card);border-top:1px solid var(--line)}
form input{flex:1;border:1px solid var(--line);background:var(--bg);color:var(--txt);border-radius:999px;padding:12px 16px;font-size:15px;outline:none}
form input:focus{border-color:var(--pri);box-shadow:0 0 0 3px rgba(37,99,235,.15)}
form button{width:46px;height:46px;border-radius:50%;border:0;background:var(--yo);color:#fff;display:grid;place-items:center;cursor:pointer;flex:none}
form button:disabled{opacity:.5}
.velo{position:absolute;inset:0;background:rgba(0,0,0,.35);display:none;align-items:flex-end;z-index:5}
.velo.on{display:flex}
.hoja{background:var(--card);width:100%;border-radius:24px 24px 0 0;padding:18px;animation:sube .25s ease-out}
@keyframes sube{from{transform:translateY(100%)}to{transform:none}}
.hoja h3{margin:0 0 12px}.seg{display:grid;grid-template-columns:1fr 1fr;background:var(--bg);border-radius:12px;padding:4px;margin-bottom:12px}
.seg button{border:0;background:transparent;color:var(--txt);padding:9px;border-radius:9px;font-weight:600;cursor:pointer}.seg button.on{background:var(--card);box-shadow:0 1px 3px rgba(0,0,0,.12)}
.pres{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:12px}
.pres button{border:1px solid var(--line);background:transparent;color:var(--txt);border-radius:12px;padding:10px;cursor:pointer;text-align:left;font-size:13px}
.pres button b{display:block;font-size:14px}
.hoja input{width:100%;padding:11px;border-radius:12px;border:1px solid var(--line);background:var(--bg);color:var(--txt);font-size:15px;margin-bottom:12px}
.listo{width:100%;padding:13px;border:0;border-radius:14px;background:var(--yo);color:#fff;font-weight:700;font-size:15px;cursor:pointer}
.pie{font-size:10.5px;color:var(--sub);text-align:center;padding:0 12px 6px;background:var(--card)}
</style></head><body>
<div class="wrap">
 <section class="hero">
  <h1>Decide si esperas tu bus <span>con datos, no con ansiedad.</span></h1>
  <p>TransportPublic te dice si tu servicio del Metropolitano está operando en el Terminal Naranjal, qué alternativas salen ahora y si te conviene esperar. Con fuente y fecha en cada respuesta.</p>
  <div class="feat"><div><i>✅</i>Horario oficial de la ATU: Metropolitano, Metro, corredores y alimentadores</div><div><i>🚫</i>Nunca inventa una hora de llegada</div><div><i>💬</i>Escribes como hablas, sin instalar nada</div></div>
  <a class="sim" href="/simulacion">🗺️ Ver mapa de buses (demo) →</a>
 </section>
 <div class="app">
  <header>
   <div class="top">
    <div class="logo"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><rect x="4" y="3" width="16" height="14" rx="3"/><path d="M4 11h16M8 21l1-4M16 21l-1-4"/><circle cx="8.5" cy="14" r=".6" fill="#fff"/><circle cx="15.5" cy="14" r=".6" fill="#fff"/></svg></div>
    <div class="tt"><b>TransportPublic</b><small><span class="dot"></span>Terminal Naranjal · responde al instante</small></div>
    <div class="acts">
     <a class="ib" href="/simulacion" title="Mapa de buses (demo)">🗺️</a>
     <button class="ib" id="nuevo" title="Nueva conversación">↺</button>
    </div>
   </div>
   <button class="hora" id="horaBtn">🕖 <span id="horaTxt"></span><span class="chip" id="horaChip"></span></button>
  </header>
  <div id="chat"></div>
  <div class="sug" id="sug"></div>
  <form id="f"><input id="t" autocomplete="off" placeholder="Pregunta, ej. ¿pasa el SX?" maxlength="300"><button id="env" aria-label="Enviar"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 2 11 13M22 2l-7 20-4-9-9-4z"/></svg></button></form>
  <div class="pie">Demo académica · AI for Developers 30X · Datos: portal QR de la ATU (09-12-2026) y © OpenStreetMap</div>
  <div class="velo" id="velo"><div class="hoja">
   <h3>¿A qué hora consultas?</h3>
   <div class="seg"><button id="mReal" class="on">Ahora</button><button id="mSim">Elegir otra hora</button></div>
   <div id="simOpts" style="display:none"><div class="pres">
    <button data-h="2026-12-15T07:10"><b>🌅 Punta mañana</b>Mar 15-dic · 07:10</button>
    <button data-h="2026-12-15T12:30"><b>☀️ Mediodía</b>Mar 15-dic · 12:30</button>
    <button data-h="2026-12-15T18:15"><b>🌆 Punta tarde</b>Mar 15-dic · 18:15</button>
    <button data-h="2026-12-15T23:30"><b>🌙 Noche</b>Mar 15-dic · 23:30</button>
   </div><input type="datetime-local" id="hdemo" value="__HORA_DEMO__"></div>
   <button class="listo" id="listo">Listo</button>
  </div></div>
 </div>
</div>
<script>
const SERVICIOS=__SERVICIOS__;
const COLORES={A:'#2563eb',B:'#16a34a',C:'#ea580c',D:'#9333ea',SX:'#dc2626',SXN:'#db2777','SXN-22A':'#be185d'};
const color=s=>COLORES[s]||'#0f766e';
const $=id=>document.getElementById(id),chat=$('chat');
let sesion=localStorage.getItem('mn_sesion')||nuevaSesion(),modo='ahora',ultimoSrv=null,ocupado=false;
function nuevaSesion(){const s=crypto.randomUUID();localStorage.setItem('mn_sesion',s);return s}
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fmt=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>');
const DIAS=['Dom','Lun','Mar','Mié','Jue','Vie','Sáb'];
function pintarHora(){const chip=$('horaChip');
 if(modo==='demo'){const d=new Date($('hdemo').value);$('horaTxt').innerHTML=`<b>${DIAS[d.getDay()]} ${d.getDate()}-${d.toLocaleString('es',{month:'short'}).replace('.','')}</b> · ${$('hdemo').value.slice(11,16)}`;chip.textContent='CAMBIAR';chip.className='chip'}
 else{$('horaTxt').innerHTML='<b>Ahora</b> · hora de Lima';chip.textContent='EN VIVO';chip.className='chip real'}}
function scroll(){chat.scrollTop=chat.scrollHeight}
function fila(html,quien){const f=document.createElement('div');f.className='fila '+quien;
 f.innerHTML=(quien==='bot'?'<div class="av">🚌</div>':'')+`<div class="msg">${html}</div>`;chat.appendChild(f);scroll();return f}
function bienvenida(){chat.innerHTML='';const b=document.createElement('div');b.className='bien';b.innerHTML=`
 <h2>Hola 👋 ¿Qué quieres saber?</h2><p>Metropolitano, Metro de Lima, corredores y alimentadores. Elige una opción o escribe tu pregunta.</p>
 <div class="ints">
  <button class="int" data-i="pasa"><i style="background:rgba(22,163,74,.14)">🚏</i><span><b>¿Pasa mi bus?</b><small>Si tu servicio está operando ahora</small></span></button>
  <button class="int" data-i="conviene"><i style="background:rgba(37,99,235,.14)">🤔</i><span><b>¿Me conviene esperar?</b><small>Tu servicio frente a las alternativas</small></span></button>
  <button class="int" data-i="llega"><i style="background:rgba(217,119,6,.14)">⏱️</i><span><b>¿En cuánto llega?</b><small>Te decimos lo que sí sabemos</small></span></button>
 </div><div id="elige"></div>`;chat.appendChild(b);
 b.querySelectorAll('.int').forEach(x=>x.onclick=()=>elegirServicio(x.dataset.i,b))}
const OTROS=[['🚇 Línea 1','¿funciona la Línea 1?'],['🚇 Línea 2','¿funciona la Línea 2?'],['🔴 Corredor Rojo','¿está operando el corredor rojo?'],['🔵 Corredor Azul','¿está operando el corredor azul?'],['🟣 Corredor Morado','¿está operando el corredor morado?'],['🟡 Corredor Amarillo','¿está operando el corredor amarillo?'],['🚐 Alimentador Naranjal','¿pasa el alimentador naranjal?']];
const PLANT={pasa:s=>`¿pasa el ${s}?`,conviene:s=>`¿me conviene esperar el ${s}?`,llega:s=>`¿en cuánto llega el ${s}?`};
function elegirServicio(i,b){b.querySelectorAll('.int').forEach(x=>x.style.borderColor=x.dataset.i===i?'var(--pri)':'');
 $('elige').innerHTML='<p style="margin:14px 0 0">¿Qué servicio?</p><div class="srvs">'+SERVICIOS.map(s=>`<button class="srv" style="background:${color(s)}" data-s="${s}">${s}</button>`).join('')+'</div><p style="margin:14px 0 0">Otros sistemas</p><div class="srvs">'+OTROS.map((o,k)=>`<button class="srv otro" style="background:#f1f5f9;color:#14213d;font-weight:700" data-k="${k}">${o[0]}</button>`).join('')+'</div>';
 $('elige').querySelectorAll('.srv:not(.otro)').forEach(x=>x.onclick=()=>enviar(PLANT[i](x.dataset.s)));
 $('elige').querySelectorAll('.srv.otro').forEach(x=>x.onclick=()=>enviar(i==='llega'?OTROS[x.dataset.k][1].replace(/^¿(funciona|está operando|pasa)/,'¿en cuánto llega'):OTROS[x.dataset.k][1]));scroll()}
function render(txt){let partes=txt.split('\n'),html='',priv='';
 if(/^Hola, soy TransportPublic/.test(partes[0])){priv=partes.shift()}
 const fuente=partes.findIndex(l=>/^Fuente:/.test(l));let pie='';if(fuente>=0){pie=partes.splice(fuente,1)[0]}
 const cuerpo=partes.join('\n').trim();let badge='';
 if(/está operando/i.test(cuerpo)&&/no está operando/i.test(cuerpo)&&/✅/.test(cuerpo))badge='<span class="badge b-ok">● Hay rutas operando</span>';
 else if(/no está operando|no va a pasar|no para en/i.test(cuerpo))badge='<span class="badge b-no">● No opera ahora</span>';
 else if(/^No sé/i.test(cuerpo.trim()))badge='<span class="badge b-warn">● No sé (y te lo digo)</span>';
 else if(/está operando/i.test(cuerpo))badge='<span class="badge b-ok">● Operando</span>';
 html=badge+fmt(cuerpo)+(pie?`<div class="fuente">📄 ${fmt(pie)}</div>`:'');return {html,priv}}
function sugerencias(){const s=ultimoSrv,b=[];
 if(s){b.push([`🤔 ¿Me conviene esperar el ${s}?`,`¿me conviene esperar el ${s}?`]);b.push([`⏱️ ¿En cuánto llega el ${s}?`,`¿en cuánto llega el ${s}?`])}
 b.push(['🚏 Otro servicio','__menu']);b.push(['🗺️ Mapa de buses','__sim']);
 $('sug').innerHTML='';for(const [t,v] of b){const x=document.createElement('button');x.textContent=t;
  x.onclick=()=>v==='__menu'?bienvenida():v==='__sim'?location.href='/simulacion':enviar(v);$('sug').appendChild(x)}}
async function enviar(txt){if(ocupado)return;ocupado=true;$('env').disabled=true;
 const m=txt.match(/\b(SXN-22A|SXN|SX|EX\d+|[ABCD])\b/i);if(m)ultimoSrv=m[1].toUpperCase();
 document.querySelector('.bien')?.remove();fila(esc(txt),'yo');
 const typ=fila('<span></span><span></span><span></span>','bot typing');const t0=Date.now();
 let j;try{const r=await fetch('/api/mensaje',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({texto:txt,sesion,hora:modo==='demo'?$('hdemo').value:null})});j=await r.json()}catch(e){j={error:'Sin conexión. Intenta de nuevo.'}}
 await new Promise(r=>setTimeout(r,Math.max(0,650-(Date.now()-t0))));typ.remove();
 if(j.respuesta){const {html,priv}=render(j.respuesta);
  if(priv){const d=document.createElement('details');d.className='priv';d.innerHTML=`<summary>🔒 Tu privacidad (toca para leer)</summary>${fmt(priv)}`;chat.appendChild(d)}
  fila(html,'bot')}else fila(esc(j.error||'Algo falló.'),'bot');
 sugerencias();ocupado=false;$('env').disabled=false;$('t').focus()}
$('f').onsubmit=e=>{e.preventDefault();const v=$('t').value.trim();if(v){$('t').value='';enviar(v)}};
$('nuevo').onclick=()=>{sesion=nuevaSesion();ultimoSrv=null;$('sug').innerHTML='';bienvenida()};
$('horaBtn').onclick=()=>$('velo').classList.add('on');
$('velo').onclick=e=>{if(e.target.id==='velo')$('velo').classList.remove('on')};
$('listo').onclick=()=>{$('velo').classList.remove('on');pintarHora()};
$('mSim').onclick=()=>{modo='demo';$('mSim').classList.add('on');$('mReal').classList.remove('on');$('simOpts').style.display=''};
$('mReal').onclick=()=>{modo='ahora';$('mReal').classList.add('on');$('mSim').classList.remove('on');$('simOpts').style.display='none'};
document.querySelectorAll('.pres button').forEach(b=>b.onclick=()=>{$('hdemo').value=b.dataset.h;pintarHora()});
$('hdemo').onchange=pintarHora;pintarHora();bienvenida();
</script></body></html>"""
