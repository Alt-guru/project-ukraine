/* Pre-launch gate (Vercel Routing Middleware): the whole site asks for a username and password
   until the project launches. To open the site to everyone, delete this file and push.
   Only a SHA-256 hash of "user:password" is stored here, never the password itself.
   A private link (?key=...) opens the site without the password: it sets a cookie for 30 days.
   To cancel the link and every cookie made with it, change LINK_HASH. */
export const config = { matcher: '/:path*' };

const HASH = '4924b4afa71c33c16712a22a1944bcd817bf4e96bfba378c881b5df95192c6a0';
const LINK_HASH = '6dfcff22894245108f54038fc5e6fa603ed4634d7cc72fd2efa8e827f8a55f99';
const COOKIE = 'yz_preview';

async function sha256(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

export default async function middleware(request) {
  const url = new URL(request.url);
  const key = url.searchParams.get('key');
  if (key && (await sha256(key)) === LINK_HASH) {
    url.searchParams.delete('key');
    return new Response(null, {
      status: 302,
      headers: {
        Location: url.pathname + url.search,
        'Set-Cookie': `${COOKIE}=${key}; Path=/; Max-Age=2592000; HttpOnly; Secure; SameSite=Lax`,
        'Cache-Control': 'no-store',
        'Referrer-Policy': 'no-referrer',
      },
    });
  }
  const cookie = (request.headers.get('cookie') || '').split(/;\s*/).find((c) => c.startsWith(COOKIE + '='));
  if (cookie && (await sha256(cookie.slice(COOKIE.length + 1))) === LINK_HASH) {
    return new Response(null, { headers: { 'x-middleware-next': '1' } });
  }
  const auth = request.headers.get('authorization') || '';
  if (auth.startsWith('Basic ')) {
    let pair = '';
    try { pair = atob(auth.slice(6)); } catch (e) { pair = ''; }
    if (pair && (await sha256(pair)) === HASH) {
      return new Response(null, { headers: { 'x-middleware-next': '1' } });
    }
  }
  return new Response('This site is not public yet.', {
    status: 401,
    headers: {
      'WWW-Authenticate': 'Basic realm="Yezret preview", charset="UTF-8"',
      'Content-Type': 'text/plain; charset=utf-8',
      'Cache-Control': 'no-store',
      'X-Robots-Tag': 'noindex, nofollow',
    },
  });
}
