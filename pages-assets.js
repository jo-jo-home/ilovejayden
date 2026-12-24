const project = new URL(self.registration.scope);
const assetPrefixes = ["/beta/", "/game-packs/", "/html5game/", "/icons/"];

self.addEventListener("install", event => {
  event.waitUntil(self.skipWaiting());
});

self.addEventListener("activate", event => {
  event.waitUntil(self.clients.claim());
});

self.addEventListener("fetch", event => {
  const request = event.request;
  const url = new URL(request.url);
  if (request.method !== "GET" || url.origin !== project.origin) return;
  if (url.pathname.startsWith(project.pathname)) return;
  if (!assetPrefixes.some(prefix => url.pathname.startsWith(prefix))) return;

  const assetUrl = new URL(url.pathname.slice(1) + url.search, project);
  event.respondWith(fetch(new Request(assetUrl, request)));
});
