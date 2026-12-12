const VERSION='1.3.3.1';
const PREFIX='asa-fabcalc:'+self.registration.scope+':';
const CACHE=PREFIX+VERSION;
const ASSETS=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS.map(url=>new Request(url,{cache:'reload'}))))));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const key of await caches.keys()){if(key.startsWith(PREFIX)&&key!==CACHE){await caches.delete(key)}else if(/^field-calculator-v(?:03|031|032|033|040)$/.test(key)){const c=await caches.open(key);if(await c.match(new URL('index.html',self.registration.scope).href))await caches.delete(key)}}await self.clients.claim()})()));
self.addEventListener('message',e=>{if(e.data?.type==='GET_VERSION'&&e.ports[0])e.ports[0].postMessage({version:VERSION});if(e.data?.type==='SKIP_WAITING')e.waitUntil(self.skipWaiting())});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||!u.href.startsWith(self.registration.scope))return;const nav=e.request.mode==='navigate';if(nav){e.respondWith((async()=>{const c=await caches.open(CACHE);return (await c.match('./index.html'))||fetch(e.request)})());return}if(!ASSETS.some(a=>new URL(a,self.registration.scope).href===u.href))return;e.respondWith(caches.open(CACHE).then(async c=>(await c.match(e.request))||fetch(e.request)))});
