// Keeps Wealth Reconnect working without a connection. Online visitors always get the latest page.
const C='amanahreconnect-v1',PAGE=new URL('./',self.location).href,CSS='https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Atkinson+Hyperlegible:wght@400;700&family=Reem+Kufi:wght@500;700&display=swap';
const fonts=async c=>{try{const r=await fetch(CSS);if(!r.ok)return;const t=await r.clone().text();await c.put(CSS,r);await Promise.all([...t.matchAll(/\/\* latin \*\/[^}]*url\((https:[^)]+)\)/g)].map(m=>c.add(m[1]).catch(()=>{})))}catch(e){}};
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(C);await c.add(new Request(PAGE,{cache:'reload'}));await fonts(c);await self.skipWaiting()})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('amanahreconnect-')&&k!==C)await caches.delete(k);await self.clients.claim()})()));
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET')return;
 if(q.mode==='navigate'&&(u.origin+u.pathname===PAGE||u.origin+u.pathname===PAGE+'index.html'))e.respondWith((async()=>{const c=await caches.open(C),old=await c.match(PAGE);
  const net=fetch(q).then(async r=>{if(r.ok&&!r.redirected)await c.put(PAGE,r.clone());return r});if(!old)return net;e.waitUntil(net.catch(()=>{}));
  // A slow or captive connection falls back to the saved copy after 4 seconds.
  return Promise.race([net.then(r=>r.ok&&!r.redirected?r:old,()=>old),new Promise(r=>setTimeout(()=>r(old),4000))])})());
 else if(u.origin===self.location.origin&&/\/amanahreconnect\/pdfjs\/[\w.]+\.js$/.test(u.pathname))e.respondWith(caches.open(C).then(async c=>{const o=await c.match(q.url);if(o)return o;const r=await fetch(q);if(r.ok)await c.put(q.url,r.clone());return r}));
 else if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))e.respondWith(caches.open(C).then(async c=>await c.match(q.url)||fetch(q)))});
