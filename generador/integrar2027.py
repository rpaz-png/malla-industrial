import re, json, os, runpy, subprocess, sys
SRC = os.environ.get('SRC', 'index_2026-2.html')   # index.html del plan 2026-2 (una sola ruta)
s = open(SRC, encoding='utf-8').read()

def gen(ruta):
    os.environ['RUTA'] = ruta; os.environ['LAYFIX'] = 'lay_%s.json' % ruta
    os.environ.pop('ORDEN', None); os.environ.pop('SEED', None)
    g = runpy.run_path('malla2027.py'); G = g['generate']('A'); return g, G

i1 = s.index('<div class="stage" id="stage" ')
i2 = s.index('<div class="stage" id="stage2" ')
old_stage = s[i1:i2]
topbar_old = re.search(r'<div class="topbar">.*?</div></div>', old_stage, re.S).group(0)
mre = re.search(r'<img class="mreasy"[^>]*>', old_stage).group(0)

TIT = "Facultad de Ingeniería - Ingeniería Industrial"
SUBS = {"pre": "Plan de estudios 2027-1 · ciclos 5 al 10 · Ruta pregrado",
        "51":  "Plan de estudios 2027-1 · ciclos 5 al 10 · Ruta 5+1 (maestría)"}
IDS = {"pre": "stage", "51": "stage3"}
LEG_NOTE = ('<div class="note">Etiquetas dentro del recuadro: <i>1FIS04</i> = curso aprobado de ciclos 1–4 '
            '&nbsp;·&nbsp; <i class="cred">70 cr. aprob.</i> = créditos aprobados del plan.</div>')
stages, dims, vls = {}, {}, {}
for ruta in ("pre", "51"):
    g, G = gen(ruta)
    sid = IDS[ruta]
    tb = topbar_old.replace('Plan de estudios · ciclos 5 al 10', SUBS[ruta])
    svg, boxes = G['svg'], G['boxes']
    if ruta == "51":       # ids propios para no chocar con la otra malla
        svg = svg.replace('id="a-', 'id="r-a-').replace('url(#a-', 'url(#r-a-')
        boxes = boxes.replace('id="b-', 'id="r-b-')
    html = ('<div class="stage" id="%s" data-tit="%s" data-sub="%s"%s>\n%s\n\n\n%s\n%s\n%s\n'
            '<div class="lg"><h3>TIPO DE RELACIÓN ENTRE CURSOS</h3><div class="lgrid">%s</div>\n%s\n%s</div></div>\n'
            % (sid, TIT, SUBS[ruta], " hidden" if ruta == "51" else "", tb, svg, boxes, mre,
               G['legend'], LEG_NOTE, G['nota_b']))
    stages[ruta] = html
    dims[ruta] = dict(LEG_Y=G['LEG_Y'], ME=G['ME'], W=G['W'])
    vls[ruta] = G['vlinks']
    print(ruta, G['LEG_Y'], G['ME'], G['nedges'])

out = s[:i1] + stages["pre"] + stages["51"] + s[i2:]

# ---- CSS ---------------------------------------------------------------
H = {k: int(v) for k, v in json.loads(os.environ.get('ALTOS', '{"pre":0,"51":0}')).items()}
for k in H:
    if not H[k]: H[k] = dims[k]['LEG_Y'] + 340
css_old = re.search(r'/\* --- medidas propias de cada malla -+ \*/\n(.*?)\n\n', out, re.S)
me = dims["pre"]['ME']; me3 = dims["51"]['ME']
css_new = ('/* --- medidas propias de cada malla --------------------------------------- */\n'
  '#stage{width:%dpx;height:%dpx}\n#stage .lg{top:%dpx}\n#stage .mreasy{left:%dpx;top:%dpx;width:%dpx}\n'
  '#stage3{width:%dpx;height:%dpx}\n#stage3 .lg{top:%dpx}\n#stage3 .mreasy{left:%dpx;top:%dpx;width:%dpx}\n'
  '#stage2{width:3368px;height:2614px}\n#stage2 .lg{top:2275px;width:3100px}\n'
  '#stage2 .box{width:520px;height:152px}\n#stage2 .nm{margin-top:7px}\n'
  '#stage2 .mreasy{left:186px;top:1754px;width:262px}\n'
  '/* bloques electivos, cursos de maestría y cambios 2027-1 */\n'
  '.ch.blq{background:#E3EEF6;color:#1B4F72}\n.ch.blq.mae{background:#F6E4EC;color:#97365F}\n'
  '.ch.nuevo{background:#E7F1DD;color:#2E6B12}\n.box.mae{background:#FCF6F9}\n'
  '.box.mae.elec{background:#F7EEF2}\n'
  % (dims["pre"]['W'], H["pre"], dims["pre"]['LEG_Y'], me[0], me[1], me[2],
     dims["51"]['W'], H["51"], dims["51"]['LEG_Y'], me3[0], me3[1], me3[2]))
out = out.replace(css_old.group(0), css_new + '\n')
out = out.replace('#stage .note{white-space:nowrap}\n', '')
# conmutador de rutas
out = out.replace('#tFA{--p:#5F901F;--p2:#C1841A}',
  '#tFA{--p:#5F901F;--p2:#C1841A}\n#rPRE{--p:#1B4F72;--p2:#17607F}\n#r51{--p:#97365F;--p2:#C1841A}\n'
  '#rutas[hidden]{display:none}\n#rsep[hidden]{display:none}')

# ---- cabecera ---------------------------------------------------------
out = out.replace('<div class="sub" id="hsub">Plan de estudios · ciclos 5 al 10</div>',
                  '<div class="sub" id="hsub">%s</div>' % SUBS["pre"])
seg_old = '<small>ciclos 5–10</small></button></div>'
assert seg_old in out
out = out.replace(seg_old, seg_old + '<div class="sep" id="rsep"></div><div class="seg" id="rutas">'
  '<button id="rPRE" class="act"><i class="pt"></i>Ruta pregrado</button>'
  '<button id="r51"><i class="pt"></i>Ruta 5+1 <small>maestría</small></button></div>', 1)

# ---- head --------------------------------------------------------------
out = out.replace('Plan vigente 2026-2.', 'Plan 2027-1 con ruta pregrado y ruta 5+1.')
out = out.replace('Ciclos 1 al 10, con conmutador entre EE.GG.CC. y Facultad.',
                  'Ciclos 1 al 10, plan 2027-1: EE.GG.CC., Facultad ruta pregrado y ruta 5+1.')
out = out.replace('content="malla-plan-estudio-26-2.png"', 'content="malla-plan-estudio-27-1-pregrado.png"')

# ---- JS ----------------------------------------------------------------
js_old = re.search(r"initStage\(S1,\[.*?\]\);[^\n]*\n", out).group(0)
out = out.replace("const S1=document.getElementById('stage'),S2=document.getElementById('stage2');",
                  "const S1=document.getElementById('stage'),S2=document.getElementById('stage2'),S3=document.getElementById('stage3');")
out = out.replace(js_old, "initStage(S1,%s);          // relaciones sin flecha (clave en el cuadro)\ninitStage(S3,%s);\n"
                  % (json.dumps(vls["pre"]), json.dumps(vls["51"])))
out = out.replace("const DIM={stage:[3368,2762],stage2:[3368,2614]}",
                  "const DIM={stage:[%d,%d],stage2:[3368,2614],stage3:[%d,%d]}" % (dims["pre"]['W'], H["pre"], dims["51"]['W'], H["51"]))
old_sw = re.search(r"/\* ---- conmutador EE\.GG\.CC\. / Facultad -+ \*/.*?S2\.hidden=true;fit\(\);", out, re.S).group(0)
new_sw = """/* ---- conmutador EE.GG.CC. / Facultad y rutas de Facultad --------------- */
const tEG=document.getElementById('tEG'),tFA=document.getElementById('tFA'),
      rPRE=document.getElementById('rPRE'),r51=document.getElementById('r51'),
      rutas=document.getElementById('rutas'),rsep=document.getElementById('rsep');
let ruta=S1;
function ver(st){
  cur.clr();cur.hidden=true;cur.style.transform='';
  cur=st;cur.hidden=false;
  if(st!==S2)ruta=st;
  tEG.classList.toggle('act',st===S2);tFA.classList.toggle('act',st!==S2);
  rutas.hidden=rsep.hidden=(st===S2);
  rPRE.classList.toggle('act',st===S1);r51.classList.toggle('act',st===S3);
  htit.textContent=st.dataset.tit;hsub.textContent=st.dataset.sub;
  document.title=st.dataset.tit;
  wrap.scrollTop=0;wrap.scrollLeft=0;
  if(mode==='fit')fit(); else ap(z);}
tEG.onclick=()=>{if(cur!==S2)ver(S2);};
tFA.onclick=()=>{if(cur===S2)ver(ruta);};
rPRE.onclick=()=>{if(cur!==S1)ver(S1);};
r51.onclick=()=>{if(cur!==S3)ver(S3);};
window.verMalla=k=>ver({eg:S2,pre:S1,m51:S3}[k]);
S2.hidden=true;S3.hidden=true;fit();"""
out = out.replace(old_sw, new_sw)
open(sys.argv[1], 'w', encoding='utf-8').write(out)
print('ok', len(out))
