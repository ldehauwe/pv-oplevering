import sys,os
src=open('src/app.html').read(); js=open('src/jspdf.umd.min.js').read()
out=src.replace('/*JSPDF*/', js.replace('</script','<\\/script'))
import base64
out=out.replace('/*LOGO*/','data:image/png;base64,'+base64.b64encode(open('src/logo-soho.png','rb').read()).decode())
open('dist/index.html','w').write(out)
open('dist/manifest.webmanifest','w').write('{"name":"PV Oplevering","short_name":"PV Oplevering","start_url":"./","display":"standalone","background_color":"#f6f8fb","theme_color":"#1f99d3","icons":[{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-180.png","sizes":"180x180","type":"image/png"}]}')
VERSIE='v6'
out=out.replace('/*VERSIE*/',VERSIE)
open('dist/index.html','w').write(out)
open('dist/sw.js','w').write(('''const C="pv-VERSIE";const F=["./","index.html","manifest.webmanifest","icon-180.png","icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:"reload"})))));self.skipWaiting();});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim();});
self.addEventListener("fetch",e=>{if(e.request.method!=="GET"||!e.request.url.startsWith(self.location.origin))return;e.respondWith(fetch(e.request.url,{cache:"no-cache"}).then(r=>{const k=r.clone();caches.open(C).then(c=>c.put(e.request,k));return r;}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match("index.html"))));});
''').replace('VERSIE',VERSIE))
