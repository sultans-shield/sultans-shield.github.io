// Keeps every Sultan's Shield app working without a connection. Opening any one of them online saves them all.
// Online visitors always get the latest page; the saved copy is used when there is no connection, or after 4 seconds on a slow one.
// Copies saved before SINCE still have the old screen time counter, so they are replaced on the next visit. The saved copy stays until the new one has arrived.
const C='sultans-shield-v1',AGE=12*36e5,SINCE=Date.parse('2026-12-28T21:26Z'),O=self.location.origin,APPS=['khatm24','khatm30days','hifz365','quranwords','wudhureconnect','salahreconnect','sahabahreconnect','waqtreconnect','amanahreconnect','duareconnect','seerahreconnect','salahtracker','asmaulhusna','flight-salah'],
 PAGES=['/',...[...APPS,'about','support','screentime'].map(a=>`/${a}/`)],FILES=['/manifest.webmanifest','/apple-touch-icon.png','/favicon.ico'],FONT=/^fonts\.(googleapis|gstatic)\.com$/;
const fonts=async(c,html)=>{const m=html.match(/href="(https:\/\/fonts\.googleapis\.com\/[^"]+)"/);if(!m)return;const u=m[1].replace(/&amp;/g,'&');if(await c.match(u))return;
 try{const r=await fetch(u);if(!r.ok)return;const t=await r.clone().text(),l=[...t.matchAll(/\/\* (?:latin|latin-ext|arabic) \*\/[^}]*url\((https:[^)]+)\)/g)].map(x=>x[1]);await Promise.all(l.map(async x=>{if(!await c.match(x))await c.add(x)}));await c.put(u,r)}catch(e){}};
const save=async(c,p)=>{const r=await fetch(O+p,{cache:'reload'});if(!r.ok||r.redirected)throw 0;const t=await r.clone().text();await c.put(O+p,r);await fonts(c,t)};
// Saves what is missing and renews copies older than 12 hours, one at a time.
let busy=null;const top=first=>busy||(busy=(async()=>{const c=await caches.open(C);for(const p of new Set([...first,...PAGES,...FILES])){try{const o=await c.match(O+p);const at=o?Date.parse(o.headers.get('date')||0):0;if(!o||at<SINCE||Date.now()-at>AGE)await save(c,p)}catch(e){}}})().finally(()=>{busy=null}));
self.addEventListener('install',e=>{self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('sultans-shield-')&&k!==C)await caches.delete(k);await self.clients.claim()})()));
self.addEventListener('message',e=>{if(e.data==='save')e.waitUntil(top(PAGES.filter(p=>e.source&&new URL(e.source.url).pathname.replace(/index\.html$/,'')===p)).then(async()=>{const c=await caches.open(C);let n=0;for(const a of APPS)if(await c.match(`${O}/${a}/`))n++;e.source&&e.source.postMessage({saved:n,of:APPS.length})}))});
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET')return;
 if(FONT.test(u.hostname)){e.respondWith(caches.open(C).then(async c=>await c.match(q.url)||fetch(q)));return}
 if(u.origin!==O)return;const p=u.pathname.replace(/index\.html$/,'');
 if(q.mode==='navigate'&&(PAGES.includes(p)||PAGES.includes(p+'/')))e.respondWith((async()=>{const c=await caches.open(C),k=O+(PAGES.includes(p)?p:p+'/'),old=await c.match(k),net=fetch(q).then(async r=>{if(r.ok&&!r.redirected&&r.type==='basic')await c.put(k,r.clone());return r});
  if(!old)return net;e.waitUntil(net.catch(()=>{}));return Promise.race([net.then(r=>r.ok||r.type==='opaqueredirect'&&!PAGES.includes(p)?r:old,()=>old),new Promise(r=>setTimeout(()=>r(old),4000))])})());
 else if(FILES.includes(u.pathname))e.respondWith(fetch(q).catch(async()=>await caches.match(q.url)||Response.error()))});
