// Recebe o alerta de mar bom. Não guarda páginas: a previsão vem sempre da internet
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('push',e=>{let d={};try{d=e.data.json()}catch(_){}e.waitUntil(self.registration.showNotification(d.t||'Bancada',{body:d.b||'Tem mar bom chegando.',icon:'/img/onda-192.png',badge:'/img/aviso.png',tag:d.g||'mar',data:{u:d.u||'/'},lang:'pt-BR'}))});
self.addEventListener('notificationclick',e=>{e.notification.close();const u=new URL(e.notification.data?.u||'/',self.location.origin);if(u.origin!==self.location.origin)return;e.waitUntil(self.clients.matchAll({type:'window',includeUncontrolled:true}).then(async l=>{for(const c of l)if(new URL(c.url).pathname===u.pathname)return u.search?c.navigate(u.href).then(x=>(x||c).focus()):c.focus();return self.clients.openWindow(u.href)}))});
