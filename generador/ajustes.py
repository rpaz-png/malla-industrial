"""Ajustes de la versión publicada (dic 2026) sobre el index.html que produce integrar2027.py:
1. Solo la malla de Facultad: se retira EE.GG.CC. y su conmutador.
2. Zoom en un botón flotante (+ / −) en la esquina inferior derecha; por defecto encaja al ancho.
3. Cada recuadro de curso se rellena con un tono claro del color de su ciclo.
Uso: python3 ajustes.py entrada.html salida.html
"""
import re, sys
s = open(sys.argv[1], encoding='utf-8').read()

# ---- 1. fuera la malla de EE.GG.CC. ----------------------------------------
i = s.index('<div class="stage" id="stage2"'); k = s.index('</div></div><script>', i)
s = s[:i] + s[k:]
s = re.sub(r'<div class="seg"><button id="tEG">.*?</button></div><div class="sep" id="rsep"></div>', '', s, count=1, flags=re.S)
s = re.sub(r'\n#stage2[^\n]*', '', s)
s = re.sub(r'/\* --- conmutador de malla -+ \*/', '/* --- conmutador de rutas ------------------------------------------------- */', s)
s = re.sub(r'#tEG\{[^}]*\}\n#tFA\{[^}]*\}\n', '', s)
s = re.sub(r'\n#rsep\[hidden\]\{display:none\}', '', s)
s = s.replace('Estudios Generales Ciencias (ciclos 1 al 4) y Facultad (ciclos 5 al 10)', 'ciclos 5 al 10 de Facultad')
s = s.replace('Ciclos 1 al 10, plan 2027-1: EE.GG.CC., Facultad ruta pregrado y ruta 5+1.', 'Ciclos 5 al 10, plan 2027-1: ruta pregrado y ruta 5+1.')

# ---- 2. zoom flotante -------------------------------------------------------
s = re.sub(r'<div class="sep"></div><div class="zoom">.*?</span></div>', '', s, count=1, flags=re.S)
s = s.replace('</div></div><script>',
  '</div></div>\n<div class="fzoom" role="group" aria-label="Zoom"><button id="bin" title="Acercar" aria-label="Acercar">+</button>'
  '<span></span><button id="bout" title="Alejar" aria-label="Alejar">−</button></div>\n<script>', 1)
s = s.replace('/* --- conmutador de rutas', '''/* --- zoom flotante -------------------------------------------------------- */
.fzoom{position:fixed;right:22px;bottom:22px;z-index:60;display:flex;flex-direction:column;
  background:#1F2C34;border:1.5px solid rgba(255,255,255,.14);border-radius:16px;overflow:hidden;
  box-shadow:0 10px 28px rgba(31,44,52,.35)}
.fzoom button{font:inherit;font-family:MEHead,MEBody,sans-serif;font-weight:700;font-size:24px;line-height:1;
  width:50px;height:48px;border:0;background:transparent;color:#fff;cursor:pointer;transition:background .14s}
.fzoom button:hover{background:#70AD47}
.fzoom span{height:1px;margin:0 10px;background:rgba(255,255,255,.18)}
body.exportando .fzoom{display:none}
/* --- conmutador de rutas''', 1)
s = re.sub(r'\.zoom\{[^}]*\}\n\.zoom button\{[^}]*\}\n\.zoom button:hover\{[^}]*\}\n\.zoom button\.act\{[^}]*\}\n\.zoom #zl\{[^}]*\}\n', '', s)

# ---- 3. recuadros teñidos con el color del ciclo ---------------------------
s = s.replace('.box{position:absolute;width:366px;height:188px;background:#fff;border:1.5px solid #D8DEDC;',
  '.box{position:absolute;width:366px;height:188px;background:color-mix(in srgb,var(--k) 22%,#fff);'
  'border:1.5px solid color-mix(in srgb,var(--k) 42%,#fff);')
s = s.replace('.box.elec{background:#EBEEEC;border-style:dashed;border-left-style:solid}',
  '.box.elec{background:color-mix(in srgb,var(--k) 11%,#fff);border-style:dashed;border-left-style:solid}')
s = s.replace('.ch{font-style:normal;font-size:17.5px;padding:2px 9px;border-radius:5px;background:#EBEEEC;',
  '.ch{font-style:normal;font-size:17.5px;padding:2px 9px;border-radius:5px;background:rgba(255,255,255,.78);')
s = s.replace('.box.mae{background:#FCF6F9}\n.box.mae.elec{background:#F7EEF2}\n', '')
s = s.replace('.ch.blq{background:#E3EEF6;color:#1B4F72}\n.ch.blq.mae{background:#F6E4EC;color:#97365F}',
  '.ch.blq{background:#fff;color:#1B4F72;border:1.5px solid #9DB9CF;padding:1px 8px}\n'
  '.ch.blq.mae{background:#fff;color:#97365F;border-color:#D7A6BC}')
s = s.replace('.ch.nuevo{background:#E7F1DD;color:#2E6B12}', '.ch.nuevo{background:#fff;color:#2E6B12;border:1.5px solid #A9CD8F;padding:1px 8px}')

# ---- 4. cursos de bloque resaltados (intercambiables entre rutas) ----------
s = s.replace('.ch.nuevo{', '.box.blk{background:#FBEBBE;border:3px dashed #C9961E;border-left:9px solid var(--k)}\n'
  '.box.blk{--k:#A97C0C !important}\n.box.elec{background:#DCEBFA;border-color:#8DB4DC;--k:#1D4E89 !important}\n.ch.nuevo{', 1)

# ---- 5. sin subtítulo en la cabecera, "posgrado" en vez de "maestría" ------
s = re.sub(r'<div class="sub" id="hsub">.*?</div>', '', s, count=1)
s = s.replace('Plan de estudios 2027-1 · ciclos 5 al 10 · ', '').replace('(maestría)', '(posgrado)')
s = s.replace('<span class="cd">MAESTRÍA</span>', '<span class="cd">POSGRADO</span>')
s = s.replace('Ruta 5+1 <small>maestría</small>', 'Ruta 5+1 <small>posgrado</small>')

# ---- 6. leyenda: 4 relaciones en columna, etiquetas y nota de la ruta -----
for pat in (r'<div class="note n2">Las <b>claves con recuadro de color</b>.*?</div>',
            r'<div class="note n2">Requisitos de .*?</div>',
            r'<div class="note n2">Los 12 créditos electivos se cubren.*?</div>'):
    s = re.sub(pat, '', s, flags=re.S)
s = s.replace('.lg h3{font-family:MEHead;font-weight:600;font-size:21px;',
              '.lg h3{font-family:MEHead;font-weight:600;font-size:28px;')
s = s.replace('.lgrid{display:flex;gap:44px;flex-wrap:wrap}', '.lgrid{display:flex;flex-direction:column;gap:14px}')
s = s.replace('.li{display:flex;align-items:center;gap:14px;font-size:23px}',
              '.li{display:flex;align-items:center;gap:18px;font-size:30px}\n.li svg{width:130px;height:24px}')
s = s.replace('.note{margin-top:20px;font-size:24px;', '.note{margin-top:24px;font-size:29px;')
s = s.replace('.note i{font-style:normal;background:#E4E9E6;color:#3D4A52;padding:2px 9px;border-radius:4px;\n  font-size:21px;',
              '.note i{font-style:normal;background:#E4E9E6;color:#3D4A52;padding:2px 9px;border-radius:4px;\n  font-size:26px;')
s = s.replace('.note.n2{margin-top:10px}', '.note.n2{margin-top:14px}')
s = s.replace('<svg width="104" height="20">', '<svg width="104" height="20" viewBox="0 0 104 20">')
import json, os
if os.environ.get('ALTOS2'):
    A2 = json.loads(os.environ['ALTOS2'])
    s = re.sub(r'#stage\{width:(\d+)px;height:\d+px\}', lambda m: '#stage{width:%spx;height:%dpx}' % (m.group(1), A2['stage']), s)
    s = re.sub(r'#stage3\{width:(\d+)px;height:\d+px\}', lambda m: '#stage3{width:%spx;height:%dpx}' % (m.group(1), A2['stage3']), s)
    s = re.sub(r'const DIM=\{stage:\[(\d+),\d+\],stage2:\[(\d+),(\d+)\],stage3:\[(\d+),\d+\]\}',
               lambda m: 'const DIM={stage:[%s,%d],stage2:[%s,%s],stage3:[%s,%d]}' % (m.group(1), A2['stage'], m.group(2), m.group(3), m.group(4), A2['stage3']), s)

# ---- JS ---------------------------------------------------------------------
s = s.replace("const S1=document.getElementById('stage'),S2=document.getElementById('stage2'),S3=document.getElementById('stage3');",
              "const S1=document.getElementById('stage'),S3=document.getElementById('stage3');")
s = s.replace("initStage(S2,[]);\n", "")
i = s.index('/* ---- zoom y arrastre'); k = s.index('</script>', i)
dims = re.search(r"const DIM=\{stage:\[(\d+),(\d+)\],stage2:\[\d+,\d+\],stage3:\[(\d+),(\d+)\]\}", s).groups()
s = s[:i] + """/* ---- zoom y arrastre ------------------------------------------------------
   Por defecto la malla encaja al ancho de la ventana; + y − acercan o alejan.
   En pantalla el lienzo sube 176 px para tapar su cabecera grande, que
   solo se muestra al exportar los PNG.                                       */
const DIM={stage:[%s,%s],stage3:[%s,%s]},SUBIDA=176;
const wrap=document.getElementById('wrap'),sizer=document.getElementById('sizer'),
      htit=document.getElementById('htit');
let cur=S1,z=1,mode='fit';
const sube=()=>document.body.classList.contains('exportando')?0:SUBIDA;
function ap(s){z=Math.min(2.5,Math.max(.12,s));
  const[W,H]=DIM[cur.id],o=sube();
  cur.style.transform='scale('+z+') translateY(-'+o+'px)';
  sizer.style.width=(W*z)+'px';sizer.style.height=((H-o)*z)+'px';}
const ajuste=()=>(wrap.clientWidth-6)/DIM[cur.id][0];
function fit(){mode='fit';ap(ajuste());requestAnimationFrame(()=>ap(ajuste()));}
function zoom(f){                       // mantiene el centro de la vista
  const cx=(wrap.scrollLeft+wrap.clientWidth/2)/z, cy=(wrap.scrollTop+wrap.clientHeight/2)/z;
  mode='libre';ap(z*f);
  wrap.scrollLeft=cx*z-wrap.clientWidth/2;wrap.scrollTop=cy*z-wrap.clientHeight/2;}
document.getElementById('bin').onclick=()=>zoom(1.25);
document.getElementById('bout').onclick=()=>zoom(1/1.25);
addEventListener('resize',()=>{if(mode==='fit')fit();});
window.modoExport=function(on){document.body.classList.toggle('exportando',!!on);ap(on?1:z);};
let dg=null;                            // arrastrar para desplazarse
wrap.addEventListener('mousedown',e=>{if(e.target.closest('.box'))return;
  dg={x:e.clientX,y:e.clientY,l:wrap.scrollLeft,t:wrap.scrollTop};wrap.classList.add('drag');});
addEventListener('mousemove',e=>{if(!dg)return;
  wrap.scrollLeft=dg.l-(e.clientX-dg.x);wrap.scrollTop=dg.t-(e.clientY-dg.y);});
addEventListener('mouseup',()=>{dg=null;wrap.classList.remove('drag');});

/* ---- conmutador de rutas ------------------------------------------------ */
const rPRE=document.getElementById('rPRE'),r51=document.getElementById('r51');
function ver(st){
  cur.clr();cur.hidden=true;cur.style.transform='';
  cur=st;cur.hidden=false;
  rPRE.classList.toggle('act',st===S1);r51.classList.toggle('act',st===S3);
  htit.textContent=st.dataset.tit;
  document.title=st.dataset.tit;
  wrap.scrollTop=0;wrap.scrollLeft=0;
  if(mode==='fit')fit(); else ap(z);}
rPRE.onclick=()=>{if(cur!==S1)ver(S1);};
r51.onclick=()=>{if(cur!==S3)ver(S3);};
window.verMalla=k=>ver({pre:S1,m51:S3}[k]);
S3.hidden=true;fit();
""" % dims + s[k:]
visible = re.sub(r'base64,[A-Za-z0-9+/=]{200,}', '', s)
for bad in ('stage2', 'tEG', 'tFA', 'bfit', 'b100', 'id="zl"', 'rsep'):
    assert bad not in visible, bad
open(sys.argv[2], 'w', encoding='utf-8').write(s)
print('ok', len(s))
