import runpy, re, json, io, contextlib, os, sys
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    runpy.run_path('check2027.py')
m = re.search(r'colisiones con cuadros (\d+) \| cruces reales (\d+)', buf.getvalue())
print(json.dumps(dict(f=os.environ.get("LAYFIX"), col=int(m.group(1)), cx=int(m.group(2)))))
