from pathlib import Path
from playwright.sync_api import sync_playwright
import json,re
root=Path(__file__).resolve().parents[1]
output=root/'tests'/'screenshots';output.mkdir(exist_ok=True)
html=(root/'index.html').read_text();html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (root/m[1]).read_text()+'</style>',html);html=html.replace('<script src="resources/ol.js" defer></script><script type="module" src="app.js"></script>','')
# Offline harness uses original source text, only substitutes fetch and worker URL.
assets={x.name:json.loads(x.read_text()) for x in (root/'data').iterdir() if x.suffix!='.js'}
js=(root/'src/data.js').read_text();js=re.sub(r'export async function load\(name\)\{[^\n]+\}', 'async function load(name){return window.testAssets[name]}',js);js=js.replace('export ','')
styles=(root/'src/styles.js').read_text();exports=re.findall(r'export const (\w+)',styles);styles=styles.replace('export ','');styles='const S=(()=>{'+styles+';return {'+','.join(exports)+'}})();'
ex=(root/'src/exports.js').read_text().replace('export ','');app=(root/'app.js').read_text();app=re.sub(r'^import .*?;\n','',app,flags=re.M);app=app.replace("new URL('./src/network.worker.js',import.meta.url)","URL.createObjectURL(new Blob([window.workerSource],{type:'text/javascript'}))");app=app.replace("setBase('light');const [bd", "$('base').value='none';setBase('none');const [bd")
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=__import__('shutil').which('chromium') or __import__('shutil').which('chromium-browser'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=1,accept_downloads=True);errors=[];logs=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('console',lambda m:logs.append(m.text) if m.type=='error' else None)
 page.set_default_timeout(5000);page.set_content(html);page.add_script_tag(content=(root/'resources/ol.js').read_text());page.evaluate('(a)=>{window.testAssets=a}',assets);page.evaluate('(s)=>{window.workerSource=s}',(root/'src/network.worker.js').read_text());page.add_script_tag(content=js+'\n'+styles+'\n'+ex+'\n'+app+'\nwindow.test={map,roads,floods,stops,networkClick,setTool,buffer,ensureNetwork,resultSource,exposed,highlight,fit};');page.wait_for_timeout(1500);print('ERRORS',errors,'LOGS',logs,'LOADING',page.locator('#loading').inner_text(),flush=True);page.wait_for_selector('#loading',state='hidden',timeout=5000)
 page.screenshot(path=str(output/'overview.png'));print('OVERVIEW',page.locator('#result').inner_text(),flush=True)
 page.locator('[data-district]').first.click();assert 'Kelapa Gading' in page.locator('#result').inner_text();
 with page.expect_download() as d:page.click('#report')
 print('CSV',d.value.suggested_filename,flush=True);page.click('#clear')
 print('TEST ASMI',flush=True);page.fill('#search','ASMI');page.locator('#suggest button').first.click();assert 'ASMI' in page.locator('#inspector').inner_text();code=page.locator('#service option').nth(1).inner_text();page.select_option('#service',code);assert 'Layanan '+code in page.locator('#scopeLabel').inner_text();page.click('#clear')
 print('TEST FLOOD',flush=True);page.fill('#search','Jl. Raya Cilincing');page.locator('#suggest button').first.click();assert 'poligon terpilih' in page.locator('#result').inner_text();page.click('#clear')
 print('TEST NETWORK',flush=True);page.click('[data-tool=iso]');page.evaluate('async()=>{await test.ensureNetwork();const c=ol.proj.fromLonLat([106.905,-6.15]);await test.networkClick(c)}');print('ISO',page.locator('#result').inner_text(),flush=True)
 assert 'Penurunan' in page.locator('#result').inner_text();page.wait_for_timeout(400);page.screenshot(path=str(output/'access.png'))
 page.click('[data-tool=route]');page.evaluate('async()=>{let g=test.roads.getFeatures()[100].getGeometry().getCoordinates()[0];await test.networkClick(g[0]);await test.networkClick(g.at(-1))}');print('ROUTE',page.locator('#result').inner_text(),flush=True);assert 'Normal' in page.locator('#result').inner_text()
 page.click('#toolsBtn');page.click('[data-tool=buffer]');page.evaluate('test.buffer(ol.proj.fromLonLat([106.87,-6.13]))');assert 'Radius' in page.locator('#result').inner_text()
 page.click('#toolsBtn');page.click('[data-tool=heat]');page.wait_for_timeout(500);page.click('#toolsBtn');page.click('[data-tool=distance]');page.locator('#map').click(position={'x':790,'y':400});page.locator('#map').dblclick(position={'x':810,'y':420});page.wait_for_timeout(300);print('DIST',page.locator('#result').inner_text(),flush=True)
 page.click('[data-tool=exposure]');page.click('#layersBtn');page.select_option('#freq','high');page.locator('#layerList input').nth(1).uncheck();page.locator('#layerList input').nth(1).check();page.click('#closeDrawer');page.set_viewport_size({'width':390,'height':844});page.click('#collapse');page.wait_for_timeout(300);page.screenshot(path=str(output/'mobile.png'));print('FINAL ERRORS',errors,'CONSOLE',logs,flush=True);assert not errors and not logs;b.close()
