import sys, os
from playwright.sync_api import sync_playwright
f = os.path.abspath(sys.argv[1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg = b.new_page(viewport={'width':3374,'height':3200}, device_scale_factor=2)
    pg.goto('file://'+f); pg.wait_for_timeout(600)
    for k, sid, name in (("pre","stage","malla-plan-estudio-27-1-pregrado.png"),("m51","stage3","malla-plan-estudio-27-1-ruta-5-1.png")):
        pg.evaluate("k=>{verMalla(k);modoExport(true);}", k)
        pg.wait_for_timeout(400)
        H = pg.evaluate("s=>document.getElementById(s).offsetHeight", sid)
        pg.screenshot(path=name, clip={'x':0,'y':0,'width':3368,'height':H})
        print(name)
    b.close()
