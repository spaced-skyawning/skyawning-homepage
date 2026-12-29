// 한 번 연 뒤에는 신호가 약해도 열리게 담아 둔다. 담아 둔 것을 먼저 보여 주고, 새 판은 뒤에서 받아 다음에 열 때 나온다.
const BOX='site-calc-1',FILES=['./','app.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(BOX).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('site-calc-')&&x!==BOX).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 const key=e.request.mode==='navigate'?'./':e.request,fresh=fetch(e.request.mode==='navigate'?'./':e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const x=r.clone();return caches.open(BOX).then(c=>c.put(key,x)).then(()=>r)}return r});
 e.waitUntil(fresh.catch(()=>{}));e.respondWith(caches.match(key).then(r=>r||fresh))});
