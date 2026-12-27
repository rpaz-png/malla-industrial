import json, subprocess, os, sys, itertools, tempfile
from concurrent.futures import ThreadPoolExecutor
ruta = sys.argv[1]; start = sys.argv[2]
def ev(lay):
    fd, p = tempfile.mkstemp(suffix='.json', dir='/tmp/lays'); os.write(fd, json.dumps(lay).encode()); os.close(fd)
    r = subprocess.run(['python3','score2.py'], env=dict(os.environ, RUTA=ruta, LAYFIX=p), capture_output=True, text=True)
    d = json.loads(r.stdout.strip().splitlines()[-1]); return d['col']*100 + d['cx']
os.makedirs('/tmp/lays', exist_ok=True)
best = json.load(open(start)); bs = ev(best); print('start', bs, flush=True)
improved = True
while improved and bs > 0:
    improved = False
    cands = []
    for i, capa in enumerate(best):
        for k in range(len(capa)-1):
            L = [list(map(list, c)) for c in best]; L[i][k], L[i][k+1] = L[i][k+1], L[i][k]; cands.append(L)
        for k in range(len(capa)):          # reinserción a distancia 2-3
            for d in (-3,-2,2,3):
                j = k+d
                if 0 <= j < len(capa):
                    L = [list(map(list, c)) for c in best]; it = L[i].pop(k); L[i].insert(j, it); cands.append(L)
    with ThreadPoolExecutor(2) as ex: sc = list(ex.map(ev, cands))
    m = min(range(len(sc)), key=lambda q: sc[q])
    print('iter', len(cands), 'best', sc[m], flush=True)
    if sc[m] < bs: bs, best, improved = sc[m], cands[m], True
json.dump(best, open('lay_%s.json' % ruta, 'w')); print('final', bs)
