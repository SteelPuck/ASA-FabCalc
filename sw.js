const VERSION='1.3.3.2';
const SCOPE=new URL(self.registration.scope);
const PREFIX='asa-fabcalc:'+SCOPE.href+':';
const CACHE=PREFIX+VERSION;
const ASSETS=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png'].map(a=>new URL(a,SCOPE).href);
const INDEX=new URL('index.html',SCOPE).href;
function inScope(url){try{const u=new URL(url);return u.origin===SCOPE.origin&&u.pathname.startsWith(SCOPE.pathname)}catch{return false}}
async function fetchAsset(url){const r=await fetch(url,{cache:'reload',redirect:'error',credentials:'same-origin'});if(!r.ok||r.redirected||r.url!==url||r.type!=='basic')throw Error('Invalid application asset');return r}
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(CACHE);try{for(const url of ASSETS)await c.put(url,await fetchAsset(url))}catch(err){await caches.delete(CACHE);throw err}})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const key of await caches.keys())if(key.startsWith(PREFIX)&&key!==CACHE)await caches.delete(key);await self.clients.claim()})()));
self.addEventListener('message',e=>{if(!e.source||!inScope(e.source.url))return;if(e.data?.type==='GET_VERSION'&&e.ports[0])e.ports[0].postMessage({version:VERSION});if(e.data?.type==='SKIP_WAITING')e.waitUntil(self.skipWaiting())});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||!inScope(u.href))return;const nav=e.request.mode==='navigate';if(nav&&(u.pathname===SCOPE.pathname||u.pathname===new URL(INDEX).pathname)){e.respondWith((async()=>{const c=await caches.open(CACHE);return (await c.match(INDEX))||fetchAsset(INDEX)})());return}if(!ASSETS.includes(u.href))return;e.respondWith(caches.open(CACHE).then(async c=>(await c.match(e.request))||fetchAsset(u.href)))});
