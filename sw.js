// THE MONSTER: service worker de paso. NUNCA cachea nada: el ant-cache ?v=N del Jefe es intocable.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));
self.addEventListener("fetch", (e) => e.respondWith(fetch(e.request)));
