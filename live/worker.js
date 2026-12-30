// Runs for /about/intro.mp4 only (see run_worker_first in wrangler.jsonc). iPhones ask for a video a piece at a time,
// and Cloudflare's static files always send the whole file, which iPhones refuse to play. This sends just the piece asked for.
// Nothing about the visitor is read, kept or sent on.
export default {
  async fetch(request, env) {
    const res = await env.ASSETS.fetch(new Request(request.url, { method: request.method }));
    if (res.status !== 200) return res;
    const headers = new Headers(res.headers);
    headers.set('Accept-Ranges', 'bytes');
    const m = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get('Range') || '');
    if (request.method !== 'GET' || !m || (!m[1] && !m[2])) return new Response(res.body, { status: 200, headers });
    const file = await res.arrayBuffer(), size = file.byteLength;
    const start = m[1] ? +m[1] : Math.max(0, size - m[2]), end = m[1] && m[2] ? Math.min(+m[2], size - 1) : size - 1;
    if (start > end) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${size}` } });
    headers.set('Content-Range', `bytes ${start}-${end}/${size}`);
    headers.set('Content-Length', String(end - start + 1));
    return new Response(file.slice(start, end + 1), { status: 206, headers });
  },
};
