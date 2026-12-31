// 인터넷이 되면 열 때마다 새 판을 먼저 받아 보여 준다. 신호가 없거나 3초 넘게 걸리면 담아 둔 판을 보여 준다.
const BOX='site-calc-2',FILES=['./','app.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'],WAIT=3000;
self.addEventListener('install',e=>e.waitUntil(caches.open(BOX).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'no-cache'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil((async()=>{const old=(await caches.keys()).filter(x=>x.startsWith('site-calc-')&&x!==BOX);await Promise.all(old.map(x=>caches.delete(x)));await self.clients.claim();
 // 예전 방식으로 열린 화면은 한 번만 새 판으로 바꾼다. 적은 숫자는 휴대폰에 남아 있다
 if(old.length)for(const c of await self.clients.matchAll({type:'window'}))c.navigate(c.url).catch(()=>{})})()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 const page=e.request.mode==='navigate'||u.href===self.registration.scope,key=page?'./':e.request,fresh=fetch(key,{cache:'no-cache'}).then(async r=>{if(r.ok){const x=r.clone();await caches.open(BOX).then(c=>c.put(key,x)).catch(()=>{})}return r});
 e.waitUntil(fresh.catch(()=>{}));
 e.respondWith((async()=>{const kept=await caches.match(key);if(!kept)return fresh;if(!page)return kept;
  return Promise.race([fresh.then(r=>r.ok?r:kept).catch(()=>kept),new Promise(r=>setTimeout(r,WAIT,kept))])})())});
