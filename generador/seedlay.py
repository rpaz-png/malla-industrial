import runpy, json, os, sys
ruta = sys.argv[1]
ORD = {
 5: ["1EST21","1INF23","1IND45","1IND44","ECO204","1MEC39","MEC266"],
 6: ["1IND47","1IND48","1IND49","1IND46","MEC245","IND231","ING217"],
 7: ["1IND52","1IND50","IDM201","IND275","IND270","1MEC07","1MEC09","IEE272"],
}
if ruta == "pre":
    ORD[8]  = ["1IND59","1IND51","2IND97","2IND99","1IND43","IND283","2IND98","IND277","1MEC10"]
    ORD[9]  = ["1IND55","1IND61","1IND56","ELEC9","1IND91","IND318","1IND54"]
    ORD[10] = ["1IND57","1IND58","IND201","IND328","ELEC10"]
else:
    ORD[8]  = ["1IND59","3IND56","IND604","2IND99","1IND43","IND283","IND606","IND277","1MEC10"]
    ORD[9]  = ["1IND55","1IND61","1IND56","MAE1","1IND91","IND318","1IND54"]
    ORD[10] = ["1IND57","1IND58","IND201","IND611","MAE2","MAE3","MAE4"]
os.environ["ORDEN"] = json.dumps(ORD); os.environ["RUTA"] = ruta
g = runpy.run_path('malla2027.py')
L, links = g['layered']({c: ORD[c] for c in ORD})
cr = g['crossings']
best = cr(L, links)
for _ in range(6):
    for i, capa in enumerate(L):
        for it in [x for x in capa if x[0] == 'd']:
            capa.remove(it)
            sc = []
            for p in range(len(capa)+1):
                capa.insert(p, it); sc.append(cr(L, links)); capa.pop(p)
            p = min(range(len(sc)), key=lambda q: (sc[q], q)); capa.insert(p, it)
    best = cr(L, links)
print(ruta, 'cruces por capas', best)
json.dump(L, open('lay_%s_base.json' % ruta, 'w'))
